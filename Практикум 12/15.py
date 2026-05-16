def ten_to_bin(x):
    if not isinstance(x, int) or x < 1:
        return "Ошибка: x не натуральное число"

    if x == 1:
        return "1"
    
    return ten_to_bin(x // 2) + str(x % 2)

print(ten_to_bin(13))
