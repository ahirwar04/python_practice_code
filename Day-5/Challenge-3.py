class Server:
    def __init__(self, name, status):
        self.name = name
        self.status = status
    def is_running(self):
        if self.status == "running":
            return "running"
        else:
            return "stopped"

o1 = Server("c1", "running")
o2 = Server("c2", "stopped")
print (o1.is_running())
print (o2.is_running())
