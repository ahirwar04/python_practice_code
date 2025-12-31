"""
Challenge 1: CPU Status Function
Write a function check_cpu(cpu_usage) that returns:
• 'High CPU' if usage > 80
• 'CPU Normal' otherwise

"""

def check_cpu(cpu_usage):
    try:
        if cpu_usage > 80:
            return "High CPU"
        else:
            return "CPU Normal"
    except:
        return "given in string"
print(check_cpu("70"))
