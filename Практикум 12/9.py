def combin(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return combin(n - 1, k - 1) + combin(n - 1, k)    #формула биномиального коэффициента (числа сочестаний)  C(n, k) = C(n-1, k-1) + C(n-1, k) 

print(combin(5,2))
