def maxlist(a):
    if len(a) == 1:
        return a[0]
    max_of_rest = maxlist(a[1:])
    return a[0] if a[0] > max_of_rest else max_of_rest  # сначала идем в конец, ничего не сравнивая, потом смотрим с конца, сравниваем по два числа

a=[4,67,67,52,6,7]
print(maxlist(a))
