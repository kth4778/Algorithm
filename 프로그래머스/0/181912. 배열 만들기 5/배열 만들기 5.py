def solution(intStrs, k, s, l):
    result = []
    
    for i in intStrs:
        t = int(i[s:s+l])
        if t > k:
            result.append(t)
    
    return result