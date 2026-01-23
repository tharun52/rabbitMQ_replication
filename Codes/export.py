import requests
import json
from datetime import datetime

RABBITMQ_HOST = "b-8976d313-d724-4bf5-a07c-d3dcd50ec8a3.mq.us-east-1.on.aws"
MANAGEMENT_PORT = 15671   # use 15671 if HTTPS
USERNAME = "admin"
PASSWORD = "admin1234567890"

OUTPUT_FILE = f"rabbitmq_definitions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

DEFINITIONS_URL = f"https://{RABBITMQ_HOST}:{MANAGEMENT_PORT}/api/definitions"

def export_definitions():
    try:
        response = requests.get(
            DEFINITIONS_URL,
            auth=(USERNAME, PASSWORD),
            timeout=10
        )

        if response.status_code != 200:
            raise Exception(f"HTTP {response.status_code}: {response.text}")

        with open(OUTPUT_FILE, "w") as f:
            json.dump(response.json(), f, indent=2)

        print(f"✅ RabbitMQ definitions exported successfully")
        print(f"📄 File: {OUTPUT_FILE}")

    except Exception as e:
        print(f"❌ Failed to export definitions: {e}")


if __name__ == "__main__":
    export_definitions()
