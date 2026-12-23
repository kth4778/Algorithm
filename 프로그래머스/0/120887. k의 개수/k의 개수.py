def solution(i, j, k):
    count = 0
    
    for i in range(i, j + 1):
        for j in str(i):
            if j == str(k):
                count += 1
    
    return count