# RabbitMQ Projects

This repository contains two RabbitMQ example projects demonstrating different exchange types and routing patterns.

## Requirements

### Software Requirements
- **Python 3.x**
- **RabbitMQ Server** (running on localhost:5673)

### Python Dependencies
Install the required package:
```bash
pip install pika
```

Or create a `requirements.txt` file:
```
pika
```

Then install:
```bash
pip install -r requirements.txt
```

## Project 1: Direct Exchange

Project 1 demonstrates a **Direct Exchange** pattern where messages are routed to queues based on exact routing key matches.

### Features
- Exchange: `orders` (direct type)
- Queues: `order_complete`, `order_cancelled`, `order_shipped`
- Routing: Each queue is bound to a specific routing key with exact matching

### How to Run

1. **Start the Consumer** (in one terminal):
```bash
cd project1
python consumer.py
```

2. **Run the Producer** (in another terminal):
```bash
cd project1
python producer.py
```

### Behavior
- Producer publishes a message with routing key `order_complete`
- Consumer listens to all three queues and processes messages based on exact routing key matches
- Only messages with exact routing key matches are delivered to their respective queues

---

## Project 2: Topic Exchange

Project 2 demonstrates a **Topic Exchange** pattern with wildcard routing patterns for more flexible message routing.

### Features
- Exchange: `orders2` (topic type)
- Queues: `queue_done`, `queue_actions`, `queue_send`
- Routing patterns:
  - `queue_done`: `order.save.done` (exact match)
  - `queue_actions`: `order.save.*` (matches one word after `order.save.`)
  - `queue_send`: `order.save.send.#` (matches zero or more words after `order.save.send.`)

### How to Run

1. **Start the Consumer** (in one terminal):
```bash
cd project2
python consumer.py
```

2. **Run the Producer** (in another terminal):
```bash
cd project2
python producer.py
```

### Behavior
- Producer publishes multiple messages with different routing keys
- Consumer uses wildcard patterns to match multiple routing keys:
  - `*` matches exactly one word
  - `#` matches zero or more words
- Multiple queues can receive the same message if routing patterns match

---

## Key Differences Between Project 1 and Project 2

| Feature | Project 1 | Project 2 |
|---------|-----------|-----------|
| **Exchange Type** | Direct | Topic |
| **Exchange Name** | `orders` | `orders2` |
| **Routing Strategy** | Exact match only | Pattern matching with wildcards |
| **Queue Binding** | Fixed routing keys | Wildcard patterns (`*`, `#`) |
| **Use Case** | Simple, exact routing | Complex, flexible routing patterns |
| **Producer Setup** | Declares exchange and queues | Only declares exchange |
| **Consumer Setup** | Subscribes to pre-declared queues | Declares queues and binds with patterns |
| **Message Flow** | One routing key → One queue | One routing key → Multiple queues (if patterns match) |

### Wildcard Examples (Project 2)
- `order.save.done` → matches `queue_done` (exact) and `queue_actions` (pattern `order.save.*`)
- `order.save.email` → matches `queue_actions` only
- `order.save.send.push.notification` → matches `queue_send` (pattern `order.save.send.#`)

---

## Connection Configuration

Both projects connect to RabbitMQ with the following parameters:
- **Host**: localhost
- **Port**: 5673
- **Virtual Host**: /
- **Username**: guest
- **Password**: guest

Make sure your RabbitMQ server is running with these settings before executing the scripts.

---

## Troubleshooting

- **Connection refused**: Ensure RabbitMQ server is running on port 5673
- **Authentication failed**: Verify username/password credentials
- **Module not found**: Run `pip install pika` to install dependencies

---

## Learning Resources

- [RabbitMQ Direct Exchange](https://www.rabbitmq.com/tutorials/tutorial-four-python.html)
- [RabbitMQ Topic Exchange](https://www.rabbitmq.com/tutorials/tutorial-five-python.html)
- [Pika Documentation](https://pika.readthedocs.io/)
