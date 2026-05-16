def function1(x):
    def check(divisor):
        if divisor * divisor > x:
            return 1
        
        if x % divisor == 0:
            return 0
        
        return check(divisor + 1)
    
    if x < 2:
        return 0
    
    return check(2)

print(function1(7))
