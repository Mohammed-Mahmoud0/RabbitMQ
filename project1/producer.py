import pika

connec_prams = pika.ConnectionParameters(
    host="localhost",
    port=5673,
    virtual_host="/",
    credentials=pika.PlainCredentials(username="guest", password="guest"),
)

connection = pika.BlockingConnection(connec_prams)
print("connected")

channel = connection.channel()

channel.exchange_declare(
    exchange="orders",
    exchange_type="direct",
    durable=True,
)

channel.queue_declare(queue="order_complete", durable=True)
channel.queue_declare(queue="order_cancelled", durable=True)
channel.queue_declare(queue="order_shipped", durable=True)

channel.queue_bind(
    exchange="orders", queue="order_complete", routing_key="order_complete"
)
channel.queue_bind(
    exchange="orders", queue="order_cancelled", routing_key="order_cancelled"
)
channel.queue_bind(
    exchange="orders", queue="order_shipped", routing_key="order_shipped"
)

print("exchange and queues declared, and bound together")

channel.basic_publish(
    exchange="orders",
    routing_key="order_complete",
    body="Order #1234 has been completed.",
)
