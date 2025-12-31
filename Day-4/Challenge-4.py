def read_file_safe(file):
    try:
        with open(file,'r') as f:
            lines = f.readlines()
            for line in lines:
                print(line)
    except FileNotFoundError as e:
        print ("file not found")
    finally:
        return "ok"

read_file_safe("Day-2\alerts.txt")
