
def large_num(list):
    max = list[0]
    for i in list:
        if i > max:
            max = i
    return max

print(large_num([6,3,2,1,3,6,10]))