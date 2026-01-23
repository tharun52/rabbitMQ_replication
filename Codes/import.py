import requests
import json

DR_HOST = "b-0c6a893c-c742-4de4-9663-6d98a39ed871.mq.us-west-2.on.aws"
MANAGEMENT_PORT = 15671  
USERNAME = "admin"
PASSWORD = "admin1234567890"

DEFINITIONS_FILE = "data.json"

BASE_URL = f"https://{DR_HOST}:{MANAGEMENT_PORT}/api"

AUTH = (USERNAME, PASSWORD)
HEADERS = {"content-type": "application/json"}


def load_definitions():
    with open(DEFINITIONS_FILE) as f:
        return json.load(f)


def create_vhost(vhost):
    url = f"{BASE_URL}/vhosts/{vhost}"
    requests.put(url, auth=AUTH)


def create_exchange(ex):
    vhost = ex["vhost"]
    name = ex["name"]
    url = f"{BASE_URL}/exchanges/{vhost}/{name}"

    payload = {
        "type": ex["type"],
        "durable": ex["durable"],
        "auto_delete": ex["auto_delete"],
        "internal": ex["internal"],
        "arguments": ex.get("arguments", {})
    }

    requests.put(url, auth=AUTH, headers=HEADERS, json=payload)


def create_queue(q):
    vhost = q["vhost"]
    name = q["name"]
    url = f"{BASE_URL}/queues/{vhost}/{name}"

    payload = {
        "durable": q["durable"],
        "auto_delete": q["auto_delete"],
        "arguments": q.get("arguments", {})
    }

    requests.put(url, auth=AUTH, headers=HEADERS, json=payload)


def create_binding(b):
    vhost = b["vhost"]
    source = b["source"]
    destination = b["destination"]
    dest_type = b["destination_type"]

    url = f"{BASE_URL}/bindings/{vhost}/e/{source}/{dest_type}/{destination}"

    payload = {
        "routing_key": b.get("routing_key", ""),
        "arguments": b.get("arguments", {})
    }

    requests.post(url, auth=AUTH, headers=HEADERS, json=payload)


def create_policy(p):
    vhost = p["vhost"]
    name = p["name"]
    url = f"{BASE_URL}/policies/{vhost}/{name}"

    payload = {
        "pattern": p["pattern"],
        "definition": p["definition"],
        "priority": p.get("priority", 0),
        "apply-to": p.get("apply-to", "all")
    }

    requests.put(url, auth=AUTH, headers=HEADERS, json=payload)


def main():
    defs = load_definitions()

    print("▶ Creating vhosts")
    for v in defs.get("vhosts", []):
        create_vhost(v["name"])

    print("▶ Creating exchanges")
    for ex in defs.get("exchanges", []):
        create_exchange(ex)

    print("▶ Creating queues")
    for q in defs.get("queues", []):
        create_queue(q)

    print("▶ Creating bindings")
    for b in defs.get("bindings", []):
        create_binding(b)

    print("▶ Creating policies")
    for p in defs.get("policies", []):
        create_policy(p)

    print("✅ Import completed successfully")


if __name__ == "__main__":
    main()
