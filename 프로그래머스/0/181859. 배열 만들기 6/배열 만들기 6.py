def solution(arr):
    result = []
    
    for i in arr:
        if not result:
            result.append(i)
        else:
            if result[-1] == i:
                result.pop()
            else:
                result.append(i)
    if not result:
        return [-1]
    return result