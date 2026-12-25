# Distributed Supermarket Sales Report

An MPI application that analyses the sales of 8 supermarket branches in parallel (sample data).

## Technique (Chapter 4: Message Passing)

Based on `scatter.py` and `gather.py` from *Python Parallel Programming Cookbook, Second Edition* (Packt).

- `comm.scatter` sends a group of branches to each process
- Each process calculates total, average and best day
- `comm.gather` collects the results on process 0, which prints the report

## What I Changed

The original examples share simple numbers. This app uses branch sales data, sends several branches to each process, and combines both operations into one report.

## How to Run

```bash
mpiexec --oversubscribe -n 4 python3 sales_report.py
```
