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
    exchange="my_exchange",
    exchange_type="direct",
    durable=True,
)
print("exchange declared")

channel.queue_declare(
    queue="my_queue",
    durable=True,
    auto_delete=False,
    arguments={"x-message-ttl": 60000},
)
print("queue declared")

channel.queue_bind(
    queue="my_queue",
    exchange="my_exchange",
    routing_key="my_routing_key",
)
print("queue bound to exchange")
