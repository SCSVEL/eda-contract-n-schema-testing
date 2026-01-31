import json
from kafka import KafkaProducer


def produce(bootstrap_servers, topic, event):
    """Send a JSON event to `topic`.

    `bootstrap_servers` may be a single string like 'localhost:9092' or a list.
    """
    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )
    producer.send(topic, event)
    producer.flush()
    producer.close()
