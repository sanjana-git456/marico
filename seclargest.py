x = list(map(int, input("Enter: ").split()))
def sl(x):
    first = second = None
    for i in range(len(x)):
        if first is None or x[i] > first:
            first,second = x[i],first
        elif x[i] < first and (second is None or x[i] > second):
            second = x[i]
    if second is None:
        return -1
    else:
        return second
print(sl(x))