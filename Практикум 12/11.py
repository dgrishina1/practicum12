def maxlist(a):
    if len(a) == 1:
        return 0
    
    max_rest_index = maxlist(a[1:])
    
    if a[0] > a[max_rest_index + 1]:
        return 0
    else:
        return max_rest_index + 1

a = [4, 67, 67, 52, 6, 7]
print(maxlist(a))
