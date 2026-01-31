import json
import pytest

# Skip Docker-dependent integration tests when Docker daemon is not reachable
try:
    import docker
    docker.from_env().ping()
except Exception:
    pytest.skip("Docker daemon not available; skipping integration tests", allow_module_level=True)

pytestmark = pytest.mark.integration

from testcontainers.kafka import KafkaContainer
from kafka.admin import KafkaAdminClient, NewTopic
from src.producer import produce
from src.consumer import consume_all
from jsonschema import validate, ValidationError


def create_topics(bootstrap_server, topics):
    admin = KafkaAdminClient(bootstrap_servers=[bootstrap_server])
    new_topics = [NewTopic(name=t, num_partitions=1, replication_factor=1) for t in topics]
    try:
        admin.create_topics(new_topics=new_topics)
    except Exception:
        # topic may already exist; ignore for idempotency in CI
        pass
    admin.close()


def load_schema(path):
    with open(path) as fh:
        return json.load(fh)


def test_order_event_flow():
    with KafkaContainer() as kafka:
        bs = kafka.get_bootstrap_server()
        create_topics(bs, ["orders"])

        order_event = {
            "event_type": "order.created",
            "version": "1.0",
            "data": {"order_id": "ord-123", "user_id": "user-1", "amount": 100.5, "currency": "USD"},
        }

        produce([bs], "orders", order_event)

        msgs = consume_all([bs], "orders", timeout_ms=5000)
        assert len(msgs) >= 1

        schema = load_schema("schemas/order.schema.json")
        validate(instance=msgs[0], schema=schema)

        # simple contract assertion: event version is supported
        assert msgs[0]["version"].startswith("1.")


def test_payment_event_flow():
    with KafkaContainer() as kafka:
        bs = kafka.get_bootstrap_server()
        create_topics(bs, ["payments"])

        payment_event = {
            "event_type": "payment.completed",
            "version": "1.0",
            "data": {"payment_id": "pay-321", "order_id": "ord-123", "amount": 100.5, "status": "completed"},
        }

        produce([bs], "payments", payment_event)

        msgs = consume_all([bs], "payments", timeout_ms=5000)
        assert len(msgs) >= 1

        schema = load_schema("schemas/payment.schema.json")
        validate(instance=msgs[0], schema=schema)

        # contract assertion example: status is expected enum
        assert msgs[0]["data"]["status"] in ("completed", "failed")
