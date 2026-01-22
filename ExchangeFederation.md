# Exchange Federation

![Exchange Federation Diagram](https://www.rabbitmq.com/assets/images/federated-exchange-1a1b58cac03ce9782dee5426e5f3d7f4.svg)

Exchange federation allows messages published to one exchange (the **upstream/source**) to be automatically replicated to another exchange (the **downstream/destination**). In this setup:

- **Upstream Exchange (Source):** The exchange from which messages are fetched (primary RabbitMQ broker).
- **Downstream Exchange (Destination):** The exchange where messages are published (replication RabbitMQ broker).

Whenever a message is published to the upstream exchange, it is automatically replicated to the downstream exchange.

Reference: [Setup RabbitMQ Exchange Federation Blog](https://jee-appy.blogspot.com/2018/08/setup-rabbitmq-exchange-federation.html)

---

## Exchange and Queue Setup Steps

> **Note:** Setting up a new user and vhost is considered best practice, but not mandatory.

1. **Create a user in the Source broker:**
    - Go to the **Admin** tab, then **Users**.
    - Create a new user `feduser` with password `fedpassword` and tag as `management` (optional).

2. **Create a vhost in the Source broker:**
    - Go to **Admin** > **Virtual Hosts**.
    - Create a new vhost named `test-vhost`.

3. **Assign permissions to the user for the vhost:**
    - Go to **Admin** > **Users**.
    - Click on the created user and assign permissions for the created vhost with `.*` for configure, write, and read.

    ![User Permissions](./imgs/feduser.png)

4. **Create an exchange in the Source broker:**
    - Go to **Exchanges**.
    - Create a new exchange `federated-exchange` of type `topic` in the `test-vhost`.

5. **Create a queue:**
    - Go to **Queues and Streams**.
    - Create a new queue `test-queue` in the `test-vhost`.
    - Bind the queue to the `federated-exchange` exchange with routing key `#` (to receive all messages) under the **Bindings** section.

    ![Exchange Setup](./imgs/federated-exchange.png)

6. **Repeat steps 1–5 in the Destination broker** to create the same user, vhost, exchange, and queue. Ensure all names match.

---

## Federation Setup Steps

1. **Create a federation upstream in the Destination broker:**
    - Go to **Admin** > **Federation Upstreams**.
    - Create a new upstream with:
      - **Name:** `broker-a-upstream`
      - **Virtual host:** `test-vhost`
      - **URI:**  
         ```
         amqps://feduser:fedpassword@b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws:5671/test-vhost
         ```
      - **Trust User-ID:** Yes

    **URI Breakdown:**
    - `amqps://` — Protocol
    - `feduser:fedpassword@` — Username and password
    - `b-d7c81c2c-a8a3-42e9-bd96-ffa5090bc0bc.mq.us-east-1.on.aws` — Source broker endpoint
    - `:5671` — AMQPS port
    - `/test-vhost` — vhost

    ![Federation Upstream](./imgs/federation_upstream.png)

    ### Federation Ack Modes

    When configuring federation, you can choose how acknowledgments (Acks) are handled between the upstream and downstream exchanges. The Ack mode impacts both reliability and performance.

    - **On Confirm:** The upstream waits for confirmation from the downstream before acknowledging the message. This is safest but may reduce throughput.
    - **On Publish:** The upstream acknowledges as soon as the message is published, without waiting for confirmation. This balances reliability and speed.
    - **No Ack:** The upstream does not wait for any acknowledgment, maximizing performance but risking message loss if the downstream is unavailable.

    **Recommendation:**  
    - Since the message gets replicated, i do not think we need `On Confirm` mode but we can still go with it since it is the safest option.
    - However, if performance is a concern and occasional message loss is acceptable, consider using `No Ack`.

2. **Create a federation policy in the Destination broker:**
    - Go to **Admin** > **Policies**.
    - Create a new policy:
      - **Name:** `federation-policy`
      - **Virtual host:** `test-vhost`
      - **Pattern:** `^federated-exchange$` (regex to match the exchange name)
      - **Definition:** `{"federation-upstream":"broker-a-upstream"}`
      - **Apply to:** Exchanges

    ![Federation Policy](./imgs/federation_policy.png)

3. **Check the federation status:**
    - Go to **Admin** > **Federation Status**.
    - Check the status of the upstream; it should show as `running` if set up correctly.

    ![Federation Status](./imgs/federation_status.png)

---

## Testing the Federation

1. Publish a message to the `federated-exchange` exchange in the Source broker.
2. Check the `test-queue` in the Source broker to confirm the message is sent.
3. Check the `test-queue` in the Destination broker to verify the message is replicated.

If the message appears in the destination broker's queue, federation is working and message replication is successful.

**Notes:**
- When a message is received in the source broker, only the source exchange acknowledges it—not the destination broker.
- To prevent message overload in the destination broker, consider:
  - Sending acknowledgments to the destination broker as well.
  - Setting a TTL (time-to-live) for messages in the destination broker.
- Federation is one-way: messages sent to the destination broker are not replicated back to the source.
- Messages published to the destination broker via federation will have a header `x-federation-upstream` indicating their origin.
- Message publish to the queue is _not replicated_, only messages published to the exchange are replicated to the downstream exchange.
- Messages already present in the source exchange before federation setup will _not be replicated_ to the destination exchange. Only new messages published after federation is configured will be replicated.  