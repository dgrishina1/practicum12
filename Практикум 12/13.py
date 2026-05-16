def odd_list(a, n):
    if n == 0:
        return []
    result = odd_list(a, n - 1)
    if a[n - 1] % 2 == 0:
        result.append(a[n - 1])
    return result

a=[67,67,48,52,6,7,3,5]
print(odd_list(a,8))
