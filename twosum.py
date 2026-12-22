x = list(map(int, input("Enter: ").split()))
t = int(input("Enter target: "))
def ts(x,t):
    start = 0
    end = len(x)-1
    while start < end:
        if x[start] + x[end] == t:
            return [start,end]
        elif x[start]+x[end] > t:
            end -= 1
        else:
            start += 1
    return -1
print(ts(x,t))