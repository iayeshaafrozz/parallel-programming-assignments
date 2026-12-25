# Electricity Bill Calculator (Dockerized)

A Flask web app running in a Docker container (Chapter 7: Cloud Computing).

Based on the "containerize a Python application" example from *Python Parallel Programming Cookbook, Second Edition* (Packt).

## What I Changed

The original page shows "Hello World!". Mine calculates an electricity bill using sample slab rates. I also used a newer Python image.

## How to Run

```bash
sudo docker build -t bill-app .
sudo docker run --rm -p 5000:5000 bill-app
```

Open http://localhost:5000. Example: 250 units = PKR 6,500
