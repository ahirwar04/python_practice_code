class user:
    def __init__(self, username):
        self.username = username
    def role(self):
        return "user"

class admin(user):
    def role(self):
        return "admin"

user1 = admin("bob")
print(user1.role())
