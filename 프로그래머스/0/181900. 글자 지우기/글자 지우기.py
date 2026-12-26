def solution(my_string, indices):
    l = len(indices)
    result = ""
    
    lst = [i for i in my_string]
    
    for i in indices:
        lst[i] = ""
    
    for i in lst:
        if i:
            result += i
    
    return result