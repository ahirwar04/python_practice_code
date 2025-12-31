class User:
    def __init__(self,username, status):
        self.username = username
        self.status = status
    def can_login(self):
        if self.status == 'active':
            return True
        else:
            return False
u1 = User('Mohan','active')

print(u1.can_login())
