x = input("Enter: ")
def rep(x):
    d = {}
    for i in x:
        if i not in d:
            d[i] = 1
        else:
            d[i] += 1
    for i in range(len(x)):
        if d[x[i]] == 1:
            return i
    return -1
print(rep(x))