import cProfile
import pstats
import time
from pathlib import Path


# ----------------------------
# Demo workload
# ----------------------------

def slow_fibonacci(n):
    """Intentionally slow recursive fibonacci"""
    if n <= 1:
        return n
    return slow_fibonacci(n-1) + slow_fibonacci(n-2)


def cpu_heavy_task():
    total = 0
    for i in range(50000):
        total += i * i
    return total


def io_task():
    time.sleep(0.2)


def main():
    slow_fibonacci(20)
    cpu_heavy_task()
    io_task()


# ----------------------------
# Profiling wrapper
# ----------------------------

if __name__ == "__main__":

    profiler = cProfile.Profile()
    profiler.enable()

    main()

    profiler.disable()

    project_root = Path(__file__).resolve().parent

    stats = pstats.Stats(profiler)

    # Keep only functions from this project. Comment out to get every functions called again.
    stats.stats = {
        func: data
        for func, data in stats.stats.items()
        if str(project_root) in func[0]
    }

    stats.strip_dirs()
    stats.sort_stats("tottime")

    log_file = Path("profiling_results.txt")
    log_file.parent.mkdir(parents=True, exist_ok=True)

    with open(log_file, "w") as f:
        stats.stream = f
        stats.print_stats(20)

    print(f"Profiling results written to {log_file}")
