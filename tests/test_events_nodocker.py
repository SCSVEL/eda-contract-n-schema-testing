import json
from jsonschema import validate


def load_schema(path):
    with open(path) as fh:
        return json.load(fh)


def test_order_event_flow_no_docker():
    order_event = {
        "event_type": "order.created",
        "version": "1.0",
        "data": {"order_id": "ord-123", "user_id": "user-1", "amount": 100.5, "currency": "USD"},
    }

    schema = load_schema("schemas/order.schema.json")
    validate(instance=order_event, schema=schema)

    # simple contract assertion: event version is supported
    assert order_event["version"].startswith("1.")


def test_payment_event_flow_no_docker():
    payment_event = {
        "event_type": "payment.completed",
        "version": "1.0",
        "data": {"payment_id": "pay-321", "order_id": "ord-123", "amount": 100.5, "status": "completed"},
    }

    schema = load_schema("schemas/payment.schema.json")
    validate(instance=payment_event, schema=schema)

    # contract assertion example: status is expected enum
    assert payment_event["data"]["status"] in ("completed", "failed")
