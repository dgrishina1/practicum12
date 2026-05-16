def ten_to_n(x, n):
    numbers = "0123456789ABCDEF"
    
    if x == 0:
        return "0"
    
    if x < n:
        return numbers[x]
    
    return ten_to_n(x // n, n) + numbers[x % n]

print(ten_to_n(10,2))
