# Challenge -7

logs = [
    "INFO App started",
    "ERROR Disk full",
    "ERROR Timeout",
    "WARNING High memory"
]
count =0
for log in logs:
    if log.startswith("ERROR"):
        count += 1
print (count)