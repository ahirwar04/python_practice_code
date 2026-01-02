class Server:
    def __init__(self, name):
        self.name = name
    def info(self):
        return self.name
    
class Webserver(Server):
    def __init__(self, name, port):
        super().__init__(name)
        self.port=port
    def info(self):
        return f'{self.name} is running on {self.port}'

s1 = Webserver("a1",80)
print(s1.info())
