class AlertWriter:
    def write_alerts(self, alerts):
        with open("alerts.txt", "w") as f:
            for alert in alerts:
                f.write(alert+ "\n")
        return "Alerts written succesfully!"

o1 = AlertWriter()
o1.write_alerts(["CPU High", "Disk Full"])