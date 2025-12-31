number = input("Enter a number")

def process_value(number):
    try:
        convert = int(number)
        division = 100/convert
        return division
    except ValueError:
        return "You lied this is not a number"
    except ZeroDivisionError:
        return "You can't divide by zero"

print(process_value(number))
