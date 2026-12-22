x = input("Enter: ")
def br(x):
    d = {"}":"{" , "]":"[" , ")":"("}
    l = []
    for i in x:
        if i not in d:
            l.append(i)
        else:
            if not l or l[-1] != d[i]:
                return False
            l.pop()
    return l == []
print(br(x))