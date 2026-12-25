"""Distributed supermarket sales report using MPI scatter and gather."""
from mpi4py import MPI

SALES = [  # (branch, daily sales in PKR)
    ("Gulshan", [85000, 92000, 78000, 99000, 120000]),
    ("Clifton", [150000, 143000, 167000, 158000, 190000]),
    ("Saddar", [67000, 72000, 69000, 81000, 95000]),
    ("North Nazimabad", [88000, 91000, 86000, 97000, 110000]),
    ("Korangi", [54000, 61000, 58000, 64000, 79000]),
    ("Malir", [49000, 52000, 57000, 55000, 68000]),
    ("DHA", [132000, 140000, 128000, 151000, 176000]),
    ("Johar", [93000, 89000, 101000, 98000, 125000]),
]

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Process 0 splits the branches into one chunk per process
chunks = [SALES[i::size] for i in range(size)] if rank == 0 else None
my_branches = comm.scatter(chunks, root=0)

results = []
for name, days in my_branches:
    total = sum(days)
    results.append((name, total, total / len(days), max(days)))
print(f"Process {rank} handled: {[r[0] for r in results]}", flush=True)

gathered = comm.gather(results, root=0)

if rank == 0:
    report = sorted((row for part in gathered for row in part),
                    key=lambda row: row[1], reverse=True)
    print(f"\n{'Branch':<18}{'Total':>10}{'Average':>12}{'Best Day':>11}")
    for name, total, average, best in report:
        print(f"{name:<18}{total:>10,}{average:>12,.0f}{best:>11,}")
    print(f"\nCompany total: PKR {sum(r[1] for r in report):,}")
    print(f"Top branch: {report[0][0]}")
