import pika

connec_prams = pika.ConnectionParameters(
    host="localhost",
    port=5673,
    virtual_host="/",
    credentials=pika.PlainCredentials(username="guest", password="guest"),
)

connection = pika.BlockingConnection(connec_prams)

channel = connection.channel()

channel.exchange_declare(
    exchange="orders2",
    exchange_type="topic",
    durable=True,
)

routing_keys = [
    "order.save.done",
    "order.save.cancel",
    "order.save.email",
    "order.save.sms",
    "order.save.send.push.notification",
]

for routing_key in routing_keys:
    channel.basic_publish(
        exchange="orders2",
        routing_key=routing_key,
        body=f"Message with routing key: {routing_key}",
    )
    print(f"Sent message with routing key: {routing_key}")
