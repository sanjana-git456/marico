x = input("Enter first: ")
y = input("Enter second: ")
def anag(x,y):
    if len(x) != len(y):
        return False
    d1 = {}
    d2 = {}
    for i in x:
        if i not in d1:
            d1[i] = 1
        else:
            d1[i] += 1
    for i in y:
        if i not in d2:
            d2[i] = 1
        else:
            d2[i] += 1
    return d1 == d2
print(anag(x,y))