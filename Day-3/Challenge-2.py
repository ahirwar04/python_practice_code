"""
Challenge 2: Login Status Function
Write a function check_login(status) that returns:
• 'User can login' if status is 'active'
• 'User account locked' if status is 'locked'
• 'Unknown status' otherwise
"""

def check_login(status):
    if status == "active":
        return "User can login"
    elif status == "locked":
        return "User account locked"
    else:
        return 'Unknown status'
print(check_login("locked"))