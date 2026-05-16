def progress(a1, r, n):
    if n == 1:
        return a1
    return progress(a1, r, n - 1) + r

print(progress(5,3,4))
