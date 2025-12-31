
try:
    status = input("Enter status : \n").lower()

    if status == "active":
        print ("User can login")
    elif status == "locked":
        print ("user account locked")
    else:
        print ("Unknown Status")
except:
    print("Wrong input")

    # 