def solution(myString, pat):
    result = 0
    l = len(myString)
    ll = len(pat)
    
    for i in range(l - ll + 1):
        if myString[i:i + ll] == pat:
            result += 1
    
    return result