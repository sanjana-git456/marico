x = list(map(int, input("Enter: ").split()))
def zero(x):
    pos = 0
    for i in range(len(x)):
        if x[i] != 0:
            x[i],x[pos] = x[pos],x[i]
            pos += 1
    return x
print(zero(x))