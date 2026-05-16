def is_natural(x):
    if not isinstance(x, int):
        return False
    if x < 1:
        return False
    return True

def numbers(x):
    if not is_natural(x):
        return
    
    print(x % 10)
    if x // 10 > 0:
        numbers(x // 10)

numbers(35346)
