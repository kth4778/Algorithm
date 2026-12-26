def solution(order):
    answer = 0
    
    for i in order:
        if "anything" == i:
            answer += 4500
        elif "americano" in i:
            answer += 4500
        else:
            answer += 5000
    
    return answer