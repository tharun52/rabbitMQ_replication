## Avoiding Overload in RabbitMQ

To prevent overload in RabbitMQ, you can use two main strategies:

### 1. Set TTL (Time-To-Live)

- **TTL can only be set at the queue level, not the exchange level.**
- To set the TTL when creating a queue, use the following argument:

    ```json
    "x-message-ttl": 60000
    ```

    Here, `60000` is the time in milliseconds (1 minute).

- **Important:** TTL must be set when creating the queue; it cannot be applied to existing queues.

- To apply TTL to all queues, create a policy:

    ```json
    "message-ttl": 60000
    ```

    ![TTL Policy Example](./imgs/ttl_policy.png)

    - The pattern in the policy can be set to match all queues.
    - Use the `x-` prefix when setting the argument directly on the queue, but omit it when setting via policy.

- **Note:** After switching to a replication broker, ensure there is a way to remove this policy to prevent message loss if the broker becomes primary.

---

### 2. Limit Queue Length

- Set a maximum length for the queue so that when the limit is reached, the oldest messages are dropped.

    ```json
    "x-max-length": 1000
    ```

    - `1000` is the maximum number of messages allowed in the queue.

    ```json
    "x-overflow": "drop-head"
    ```

    - This tells RabbitMQ to drop the oldest messages when the max length is reached.

- To set these limits via policy:

    ```json
    "max-length": 1000
    "overflow": "drop-head"
    ```

    ![Queue Length Policy Example](./imgs/queue_length_policy.png)

- **Other overflow options:**
    - `reject-publish`: Rejects new messages when the max length is reached (not recommended for disaster recovery scenarios).

