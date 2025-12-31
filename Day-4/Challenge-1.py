command = None
def convert_to_int(string):
    try:
        num = int(string)
        return num
    except ValueError as e:
        return f"Invalid Number {e}"
while command != "N" or command == "Y":      
    inp = input("Enter what have you in your mind today!\n")
    print (convert_to_int(inp))
    command = input("Want to continue! [Y/N]")

