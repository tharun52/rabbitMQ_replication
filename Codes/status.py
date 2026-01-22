import requests
import time
from datetime import datetime

RABBITMQ_HOST = "b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws"
MANAGEMENT_PORT = 15671   # use 15671 for HTTPS if enabled
USERNAME = "admin"
PASSWORD = "admin1234567890"

CHECK_INTERVAL_SECONDS = 60

HEALTHCHECK_URL = f"https://{RABBITMQ_HOST}:{MANAGEMENT_PORT}/api/healthchecks/node"

def check_broker_status():
    try:
        response = requests.get(
            HEALTHCHECK_URL,
            auth=(USERNAME, PASSWORD),
            timeout=5
        )

        if response.status_code == 200:
            data = response.json()
            return data.get("status") == "ok"
        return False

    except Exception:
        return False


if __name__ == "__main__":
    print("Starting RabbitMQ health monitor (HTTP API)...\n")

    while True:
        status = check_broker_status()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if status:
            print(f"[{timestamp}] RabbitMQ STATUS: ACTIVE ✅")
        else:
            print(f"[{timestamp}] RabbitMQ STATUS: DOWN ❌")

        time.sleep(CHECK_INTERVAL_SECONDS)
