# Bulk Password Hasher (Process Pool)

A Python parallel programming assignment that uses a pool of processes to hash many passwords at the same time.

## Description

This application simulates a system that imports many user accounts at once and must hash every password before storing it. Hashing is deliberately slow and CPU-heavy, so it is a good fit for process-based parallelism. The program hashes 100 users first one by one (serial), then again using a pool of 4 worker processes, and compares the two timings.

## Technique Used (Chapter 3: Process-Based Parallelism)

The code is based on the "Using a Process Pool" example from *Python Parallel Programming Cookbook, Second Edition* (Packt), Chapter 3.

Concepts used:

- `multiprocessing.Pool` with 4 worker processes
- `pool.map()` to spread the work across the processes
- `pool.close()` and `pool.join()` to finish cleanly
- `hashlib.pbkdf2_hmac` (SHA-256, 100,000 iterations) as the CPU-heavy task
- `time.perf_counter()` to measure serial time vs pool time

## What I Changed

| Original example | My application |
|---|---|
| Squares the numbers 0 to 99 | Hashes 100 usernames and passwords |
| Very light calculation per item | Heavy PBKDF2 hashing per item |
| Only prints the pool output | Compares serial vs parallel time and prints the speedup |
| No result check | Checks that serial and parallel results are identical |

## How to Run

Requirements: Python 3 (no extra libraries needed).

    git clone https://github.com/iayeshaafrozz/parallel-programming-assignments.git
    cd parallel-programming-assignments
    python3 chapter-3/bulk_password_hasher.py

## Sample Output

    First 3 hashed users:
    user_001 -> 12dcc7b87af75b854bac...
    user_002 -> 3c9c8ff44d28f8f30750...
    user_003 -> 2c2e80c39d169b7f5c5b...
    Total users hashed : 100
    Results match      : True
    Serial time        : 5.62 seconds
    Pool time (4)      : 3.11 seconds
    Speedup            : 1.81x

## Observation

The pool version was about 1.81x faster. The speedup is less than 4x because creating processes and sending data between them has overhead, and the number of physical CPU cores on the machine is also a limit.

## Author

Ayesha Afroz, UIT University
