def solution(s):
    # 97 122
    
    alpha_dict = {}
    
    for i in range(97, 123):
        alpha_dict[chr(i)] = 0
    
    for alpha in s:
        alpha_dict[alpha] += 1
    
    result = ''
    
    for alpha in alpha_dict:
        if alpha_dict[alpha] == 1:
            result += alpha
    
    return result