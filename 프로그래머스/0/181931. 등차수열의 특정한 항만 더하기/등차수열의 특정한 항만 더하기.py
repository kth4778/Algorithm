def solution(a, d, included):
    p = [a + d * i for i in range(len(included))]
    result = 0
    
    for i in range(len(included)):
        if included[i]:
            result += p[i]
        
    return result