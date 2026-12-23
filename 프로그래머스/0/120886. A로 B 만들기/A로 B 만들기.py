def solution(before, after):
    case_1 = []
    case_2 = []
    
    for i in range(len(before)):
        case_1.append(before[i])
        case_2.append(after[i])
    
    case_1.sort()
    case_2.sort()
    
    return int(case_1 == case_2)