x = list(map(int, input("Enter: ").split()))
def uni(x):
    pos = 1
    for i in range(1,len(x)):
        if x[i] != x[pos-1]:
            x[pos] = x[i]
            pos += 1
    return pos
print(uni(x))