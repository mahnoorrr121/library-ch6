# Distributed Library Management System

## Theory
Distributed programming runs parts of one system as separate programs that communicate over a network.
- **Sockets:** low-level connection between a server and a client.
- **Pyro4:** call methods of an object that lives in another process.
- **Celery:** send tasks to a queue, and a worker runs them in the background.

## Use case
A library shares its time and catalog, serves remote requests across branches, and calculates fines in the background.

## How to run
Requires Python. Install packages with `pip install -r requirements.txt`. Use a separate terminal for each server.

| Example | Start first | Then run |
|---|---|---|
| Time | `python sockets/time_server.py` | `python sockets/time_client.py` |
| File transfer | `python sockets/file_server.py` | `python sockets/file_client.py` |
| Remote object | `python -m Pyro4.naming`, `python pyro/library_server.py` | `python pyro/library_client.py` |
| Chain | `python -m Pyro4.naming`, `python pyro/chain.py 1` (also 2 and 3) | `python pyro/chain_client.py` |
| Celery | in `celery_app`: `python -m celery -A tasks worker --pool=solo -l info` | in `celery_app`: `python send_task.py` |

## Conclusion
Sockets give full control, Pyro4 hides the networking, and Celery suits background jobs. SQLite replaces RabbitMQ here for easy local testing and is not meant for production.

## Credit
Adapted from Chapter 6 of [Python Parallel Programming Cookbook, Second Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition) (Packt, MIT License).
