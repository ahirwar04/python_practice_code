logs = [
    "INFO App started",
    "ERROR Disk full",
    "ERROR Timeout",
    "WARNING High memory",
    "ERROR aayi hai"
]

def count_error_logs(logs):
    count =0 
    for log in logs:
        if log.startswith("ERROR"):
            count += 1
    return count
print(count_error_logs(logs))