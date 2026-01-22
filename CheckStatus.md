# Checking Broker Status

To monitor your broker's status, use the [`status.py`](./Codes/status.py) script.  
You can change how often health checks run by updating the `CHECK_INTERVAL_SECONDS` variable in the script.

AmazonMQ brokers provide a default endpoint for health status. Access it at:

```
https://{RABBITMQ_HOST}:{MANAGEMENT_PORT}/api/healthchecks/node
```
