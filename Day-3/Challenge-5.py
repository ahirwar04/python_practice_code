alerts = [
    "CPU High on srv1",
    "Disk Full on srv2",
    "Memory Leak detected",
    "Network latency high"
]


def write_alerts(alerts):
    try:
        with open ("alert.txt","w") as f:
            for alert in alerts:
                f.write(alert +"\n")
            f.close()
        return 1
    except:
        return "exception"
print(write_alerts(alerts))
