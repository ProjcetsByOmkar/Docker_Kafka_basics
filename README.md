# Docker + Apache Kafka: Python Producer and Consumer

A small hands-on project for understanding how **Docker**, **Docker Compose**, and **Apache Kafka** work together. It runs Kafka in a container and uses two Python containers to send and receive a message.

## What this project does

1. Docker Compose starts a single-node Apache Kafka broker.
2. The Python producer sends the message `Hello Kafka` to the Kafka topic `orders`.
3. The Python consumer subscribes to `orders` and prints messages it receives.

This is a minimal learning project—not a production Kafka deployment.

## Architecture

```text
                  Docker Compose network
┌──────────────────────────────────────────────────────────┐
│                                                          │
│   ┌──────────────────┐       ┌────────────────────────┐   │
│   │ Python Producer  │──────▶│                        │   │
│   │                  │       │     Apache Kafka       │   │
│   └──────────────────┘       │                        │   │
│                              │   Topic: orders        │   │
│   ┌──────────────────┐       │   3 partitions         │   │
│   │ Python Consumer  │◀──────│                        │   │
│   │                  │       └────────────────────────┘   │
│   └──────────────────┘                                   │
│                                                          │
└──────────────────────────────────────────────────────────┘
                              │
                              │ Port 9092
                              ▼
                         Your machine
```

The producer and consumer connect to Kafka using `kafka:9092`. Here, `kafka` is the Kafka service name on the Docker Compose network.

## Project structure

```text
kafka/
├── docker-compose.yml
├── .env                  # Local configuration; do not commit
├── .gitignore
├── producer/
│   ├── Dockerfile
│   ├── producer.py
│   └── requirements.txt
└── consumer/
    ├── Dockerfile
    ├── consumer.py
    └── requirements.txt
```

## Technologies used

- **Docker** — packages the producer and consumer into containers.
- **Docker Compose** — defines and runs the Kafka, producer, and consumer services.
- **Apache Kafka** — message broker that stores and distributes messages through topics.
- **Python 3.11** — language used for the producer and consumer.
- **kafka-python** — Python client library used to communicate with Kafka.

## Prerequisites

- Docker Desktop (or Docker Engine with the Compose plugin)
- Git
- A terminal

Make sure Docker is running before starting the project.

## Run the project

Open a terminal in the `kafka` project directory—the directory containing `docker-compose.yml`.

### 1. Configure environment variables

The project uses a `.env` file for configuration. Create it from the example below if it is not already present:

```env
KAFKA_BOOTSTRAP_SERVERS=kafka:9092
KAFKA_TOPIC=orders
KAFKA_GROUP_ID=order-consumer-group
KAFKA_AUTO_OFFSET_RESET=earliest
PYTHONUNBUFFERED=1
```

Keep `.env` out of Git. The included `.gitignore` is configured to ignore it.

### 2. Start Kafka

```bash
docker compose up -d kafka
```

Check that the Kafka container is running:

```bash
docker compose ps
```

Allow Kafka a little time to finish starting before launching the Python services. The Compose `depends_on` entries define startup order, but do not wait for Kafka to become ready.

### 3. Start the consumer

```bash
docker compose up -d --build consumer
```

Follow its logs:

```bash
docker compose logs -f consumer
```

The consumer waits for messages on the `orders` topic.

### 4. Run the producer

In a second terminal, from the same project directory, run:

```bash
docker compose run --rm producer
```

The producer sends `Hello Kafka` once, flushes the message, and exits. You should see the message appear in the consumer logs.

To send another message, run the producer command again.

### 5. Stop the project

```bash
docker compose down
```

This stops and removes the containers and the Compose network. This project does not define a persistent Kafka data volume, so do not rely on messages surviving container removal.

## Configuration explained

| Variable | Purpose | Default |
|---|---|---|
| `KAFKA_BOOTSTRAP_SERVERS` | Kafka address used by the Python clients | `kafka:9092` in `.env` |
| `KAFKA_TOPIC` | Topic used to publish and consume messages | `orders` |
| `KAFKA_GROUP_ID` | Consumer group identifier | `order-consumer-group` |
| `KAFKA_AUTO_OFFSET_RESET` | Where a new consumer group starts when it has no committed offset | `earliest` |
| `PYTHONUNBUFFERED` | Makes Python output appear promptly in container logs | `1` |

## What to learn from this project

### Docker

- What an image and a container are.
- How a Dockerfile builds an image.
- How `COPY`, `WORKDIR`, and `CMD` work.
- How containers are isolated but can communicate over a Docker network.

### Docker Compose

- How multiple services are defined in `docker-compose.yml`.
- How `build` creates images for the Python services.
- How `ports` publishes Kafka's port to the host.
- How `env_file` passes configuration into containers.
- How `depends_on` controls startup order—and why it does not guarantee service readiness.

### Kafka

- **Broker:** the Kafka server that receives, stores, and serves messages.
- **Topic:** a named stream of messages; this project uses `orders`.
- **Producer:** an application that writes messages to a topic.
- **Consumer:** an application that reads messages from a topic.
- **Consumer group:** a group identity used by Kafka to coordinate consumers.
- **Bootstrap server:** the address a client uses to connect to Kafka.

The Kafka service is configured as a single-node KRaft broker/controller, so this project does not require ZooKeeper. It configures three partitions for the topic's default partition count.

## Useful Docker commands

```bash
# List running containers
docker compose ps

# View Kafka logs
docker compose logs -f kafka

# View consumer logs
docker compose logs -f consumer

# Rebuild the Python images
docker compose build

# Stop and remove the services
docker compose down

# Stop services and remove Compose-managed volumes, if any
docker compose down -v
```

## Current limitations

- Kafka runs as a single broker; there is no replication or high availability.
- The producer sends one hard-coded message and then exits.
- The consumer runs continuously and prints message values.
- There is no schema registry, authentication, encryption, monitoring, or automated test suite.
- The Compose configuration uses the `latest` Kafka image tag, so the image version can change over time.
- The Python services depend on Kafka being ready; `depends_on` alone does not provide a readiness check.

## Ideas for improvements

- Add a health check for Kafka and make the application services wait for broker readiness.
- Accept producer messages from command-line arguments or user input.
- Send JSON order events instead of a hard-coded string.
- Add error handling, retries, and graceful consumer shutdown.
- Pin the Kafka image to a specific version.
- Add tests and a README section with expected sample output.

---

**Purpose:** A beginner-friendly project to practise containerizing Python applications and exchanging messages through Apache Kafka using Docker Compose.
