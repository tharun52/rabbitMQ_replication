import pika
import ssl
import time
from datetime import datetime

RABBITMQ_HOST = "b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws"
USERNAME = "admin"
PASSWORD = "admin1234567890"
QUEUE_NAME = "demo-queue"
FILE_PATH = "/home/ubuntu/messages.log"

credentials = pika.PlainCredentials(USERNAME, PASSWORD)

context = ssl.create_default_context()
ssl_options = pika.SSLOptions(context)

parameters = pika.ConnectionParameters(
    host=RABBITMQ_HOST,
    port=5671,
    credentials=credentials,
    ssl_options=ssl_options
)

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

channel.queue_declare(queue=QUEUE_NAME, durable=True)

# IMPORTANT: Only receive one message at a time until it is ACKed
channel.basic_qos(prefetch_count=1)

def callback(ch, method, properties, body):
    message = body.decode()
    print(f"Received: {message}")

    with open(FILE_PATH, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

    print("Waiting 10 seconds before ACK...")
    time.sleep(10)

    ch.basic_ack(delivery_tag=method.delivery_tag)
    print("ACK sent")

channel.basic_consume(
    queue=QUEUE_NAME,
    on_message_callback=callback,
    auto_ack=False
)

print("Consumer started. Waiting for messages...")
channel.start_consuming()
