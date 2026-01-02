class server:
    def __init__(self, name):
        self.name = name
    
class webserver(server):
    def __init__(self, name, port):
        super().__init__(name)
        self.port=port

s1 = webserver("a1",80)
print(f'{s1.name}, {s1.port}')
