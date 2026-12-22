x = list(map(int, input("Enter: ").split()))
k = int(input("Enter k: "))
def mcs(x,k):
    s = sum(x[:k])
    best = s
    for i in range(k,len(x)):
        s += x[i]-x[i-k]
        best = max(best,s)
    return best
print(mcs(x,k))