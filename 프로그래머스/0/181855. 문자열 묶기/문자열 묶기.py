def solution(strArr):
    alpha_list = [[] for _ in range(31)]
    
    for i in strArr:
        alpha_list[len(i)].append(i)
    
    p = [len(i) for i in alpha_list]
    
    return max(p)
        