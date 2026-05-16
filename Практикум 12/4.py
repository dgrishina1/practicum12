def progress(a1, r, n):
    if n == 1:
        return a1
    return progress(a1, r, n - 1) + r

def sum_progress(a1, r, n):
    if n == 1:
        return a1
    return sum_progress(a1, r, n - 1) + progress(a1, r, n)

print(sum_progress(5,3,4))
