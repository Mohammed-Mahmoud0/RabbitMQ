import pika

connec_prams = pika.ConnectionParameters(
    host="localhost",
    port=5673,
    virtual_host="/",
    credentials=pika.PlainCredentials(username="guest", password="guest"),
)

connection = pika.BlockingConnection(connec_prams)

channel = connection.channel()


def callback(ch, method, properties, body):
    print(f"Received message: {body} from queue: {method.routing_key}")


channel.queue_declare(queue="queue_done", durable=True)
channel.queue_bind(
    exchange="orders2",
    queue="queue_done",
    routing_key="order.save.done",
)

channel.queue_declare(queue="queue_actions", durable=True)
channel.queue_bind(
    exchange="orders2",
    queue="queue_actions",
    routing_key="order.save.*",
)

channel.queue_declare(queue="queue_send", durable=True)
channel.queue_bind(
    exchange="orders2",
    queue="queue_send",
    routing_key="order.save.send.#",
)

channel.basic_consume(queue="queue_done", on_message_callback=callback, auto_ack=True)
channel.basic_consume(
    queue="queue_actions", on_message_callback=callback, auto_ack=True
)
channel.basic_consume(queue="queue_send", on_message_callback=callback, auto_ack=True)

channel.start_consuming()
