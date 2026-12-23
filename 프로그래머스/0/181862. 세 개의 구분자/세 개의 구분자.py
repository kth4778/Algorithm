def solution(myStr):
    answer = [myStr]
    next_answer = []
    alpha_list = ["a", "b", "c"]
    
    for alpha in alpha_list:
        for i in answer:
            for j in i.split(alpha):
                next_answer.append(j)
        answer = next_answer
        next_answer = []
            
    result = []
    
    for i in answer:
        if i:
            result.append(i)
    
    if not i:
        return ["EMPTY"]
    return result