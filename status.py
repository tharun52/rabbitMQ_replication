import pika
import ssl
import time
from datetime import datetime

RABBITMQ_HOST = "b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws"
PORT = 5671
USERNAME = "admin"
PASSWORD = "admin1234567890"

CHECK_INTERVAL_SECONDS = 60 

credentials = pika.PlainCredentials(USERNAME, PASSWORD)

context = ssl.create_default_context()
ssl_options = pika.SSLOptions(context)

parameters = pika.ConnectionParameters(
    host=RABBITMQ_HOST,
    port=PORT,
    credentials=credentials,
    ssl_options=ssl_options,
    blocked_connection_timeout=5,
    connection_attempts=1,
    socket_timeout=5
)

def check_broker_status():
    try:
        connection = pika.BlockingConnection(parameters)
        connection.close()
        return True
    except Exception as e:
        return False

if __name__ == "__main__":
    print("Starting RabbitMQ health monitor...\n")

    while True:
        status = check_broker_status()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if status:
            print(f"[{timestamp}] RabbitMQ STATUS: ACTIVE")
        else:
            print(f"[{timestamp}] RabbitMQ STATUS: DOWN ❌")

        time.sleep(CHECK_INTERVAL_SECONDS)
