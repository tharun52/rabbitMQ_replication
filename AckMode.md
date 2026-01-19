# RabbitMQ Disaster Recovery Setup Test

## 1. Creating a RabbitMQ Broker with AmazonMQ

1. Go to the **AmazonMQ console** on AWS and create a new broker with these settings:
    - **Broker engine:** RabbitMQ
    - **Deployment mode:** Single instance (for testing; use Cluster deployment for production)
      - *Note: Cluster mode is for different AZs, not different regions.*
    - **Instance type:** `mq.m7g.medium`
    - **Set username and password**
    - **Public accessibility:** Enable for testing

2. After creation, access the broker console using the provided URL and log in with your credentials.

    - **Example:**
      - URL: `https://b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws/`
      - Username: `admin`
      - Password: `admin1234567890`

---

## 2. Testing RabbitMQ ACK Modes

1. **Create a Queue:**
    - Go to the **Queues and streams** tab.
    - Add a queue named `demo-queue`.
    - **Durability:** Durable
    - **Virtual host:** `/`

2. **Publish a Message:**
    - Click on the `demo-queue`.
    - Go to the **Publish message** tab.
    - Set the message body to `"Test Message"`.
    - Click **Publish message**.
    - Confirm the message was published.

**Publishing message:**

![Publishing a message to the queue](./imgs/send_message.png))

3. **Retrieve the Message:**
    - Go to the **Get messages** tab.
    - Set **Ack mode** to `Auto Ack`.
    - Click **Get messages**.
    - You should see `"Test Message"` retrieved.
    - Try to get the message again; it should not appear (auto-acknowledged).

4. **Test Nack with Requeue:**
    - Set **Ack mode** to `Nack message requeue true`.
    - Retrieve the message; it will reappear since it was not acknowledged.

**Getting message:**

![Getting message from the queue](./imgs/get_message.png)

---

## 3. Testing with an Example Consumer

1. **Set up a test consumer:**
    - Launch an EC2 instance.
    - Run the [`10s_test.py`](./10s_test.py) script to test ACK modes.

    - The script:
      - Waits 10 seconds before sending ACK.
      - Sets `auto_ack=False` to simulate consumer crash scenarios.

2. **Test Scenarios:**

    - **With crash (before ACK):**
      ```output
      $ python3 10s_test.py 
      Consumer started. Waiting for messages...
      Received: hi from queue
      Waiting 10 seconds before ACK...
      KeyboardInterrupt
      ```

    - **Without crash:**
      ```output
      $ python3 10s_test.py 
      Consumer started. Waiting for messages...
      Received: hi from queue
      Waiting 10 seconds before ACK...
      ACK sent
      ```

    - If the consumer crashes before sending ACK, the message is requeued and received again when the consumer restarts.

> **Suggestion:**  
> Add a diagram illustrating the message flow and ACK/NACK behavior, and a screenshot of the consumer output in the terminal.

---