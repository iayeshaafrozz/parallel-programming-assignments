# Bulk Password Hasher - Chapter 3: Process Based Parallelism
# Based on the "Using a Process Pool" recipe, rewritten as my own example.
import hashlib
import multiprocessing
import time


def hash_password(user):
    username, password = user
    salt = username.encode()
    # PBKDF2 is intentionally slow, so it is a good CPU-bound task
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return (username, digest.hex())


if __name__ == '__main__':
    users = [("user_%03d" % i, "Pass@word%d" % (i * 7)) for i in range(1, 101)]

    # Normal (serial) hashing
    start = time.perf_counter()
    serial_results = [hash_password(u) for u in users]
    serial_time = time.perf_counter() - start

    # Parallel hashing with a pool of 4 processes
    start = time.perf_counter()
    pool = multiprocessing.Pool(processes=4)
    pool_results = pool.map(hash_password, users)
    pool.close()
    pool.join()
    pool_time = time.perf_counter() - start

    print("First 3 hashed users:")
    for username, hashed in pool_results[:3]:
        print(username, "->", hashed[:20] + "...")
    print("Total users hashed :", len(pool_results))
    print("Results match      :", serial_results == pool_results)
    print("Serial time        : %.2f seconds" % serial_time)
    print("Pool time (4)      : %.2f seconds" % pool_time)
    print("Speedup            : %.2fx" % (serial_time / pool_time))
