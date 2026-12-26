def solution(arr):
    count = 0
    q = len(arr)
    l = len(arr)
    
    while l >= 2:
        l //= 2
        count += 1
    if q == 2 ** count:
        return arr
    
    for _ in range(2 ** (count + 1) - q):
        arr.append(0)
        
    return arr