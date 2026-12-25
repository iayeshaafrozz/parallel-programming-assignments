# Food Order System

A client-server app using **TCP sockets** (Chapter 6: Distributed Python).

Based on the `socket` example (`server.py`, `client.py`) from *Python Parallel Programming Cookbook, Second Edition* (Packt).

## What I Changed

The original server sends the current time. Mine receives a food order, calculates the bill and sends it back. It also rejects invalid orders.

## How to Run

Terminal 1:

```bash
python3 server.py
```

Terminal 2:

```bash
python3 client.py
```

Example input: `burger 2, drink 1` (total PKR 1000)
