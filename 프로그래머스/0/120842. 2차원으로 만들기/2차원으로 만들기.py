def solution(num_list, n):
    l = len(num_list)
    result = [[] for _ in range(l // n)]
    
    for i in range(l // n):
        for j in range(n):
            result[i].append(num_list[(i * n + j)])
    
    return result