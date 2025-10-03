import time

# Generator: read logs line by line from server.log
def read_logs():
    with open("server.log", "r") as f:
        for line in f:
            yield line.strip()

# Decorator: measure execution time
def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper

# Extract all ERROR logs
@time_it
def extract_errors(logs):
    return [log for log in logs if "ERROR" in log]

# Unique log levels
@time_it
def unique_levels(logs):
    return {log.split(",")[1] for log in logs}

# Count logs per level
@time_it
def level_count(logs):
    levels = unique_levels(logs)
    return {level: sum(1 for log in logs if f",{level}," in log) for level in levels}

# Main Program
if __name__ == "__main__":
    all_logs = list(read_logs())

    print("\nERROR Logs:")
    for log in extract_errors(all_logs):
        print(log)

    print("\nUnique Levels:", unique_levels(all_logs))
    print("\nLevel Count:", level_count(all_logs))