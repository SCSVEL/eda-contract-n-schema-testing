import json
from kafka import KafkaConsumer


def consume_all(bootstrap_servers, topic, timeout_ms=10000):
    """Consume messages from `topic` and return a list of decoded JSON payloads."""
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers=bootstrap_servers,
        auto_offset_reset="earliest",
        consumer_timeout_ms=timeout_ms,
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    )
    results = [msg.value for msg in consumer]
    consumer.close()
    return results
