def search(a, x):
    if not a:
        return 0
    
    if a[0] == x:
        return 1
    
    return search(a[1:], x)

a=[67,69,48,52,6,7,67]
print(search(a,67))
