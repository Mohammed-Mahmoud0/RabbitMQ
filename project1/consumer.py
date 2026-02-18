from calendar import c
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


def callback(ch, method, properties, body):
    print(f"Received message: {body} from queue: {method.routing_key}")

channel.basic_consume(
    queue="order_complete",
    on_message_callback=callback,
    auto_ack=True
)

channel.basic_consume(
    queue="order_cancelled",
    on_message_callback=callback,
    auto_ack=True
)

channel.basic_consume(
    queue="order_shipped",
    on_message_callback=callback,
    auto_ack=True
)

channel.start_consuming()