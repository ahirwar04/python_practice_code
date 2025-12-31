def safe_divide(a,b):
    try:
        division = a/b
        print (division)
    except ZeroDivisionError:
       print("Divided by zero")
    else:
        print("Number divided successfully!")
print(safe_divide(5,2))