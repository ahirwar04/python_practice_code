# Challenges - 6
alerts = ["CPU High", "Disk Full", "Memory Leak"]

with open("alerts.txt", "w") as f:
    for alert in alerts:
        f.write(alert + "\n")
        