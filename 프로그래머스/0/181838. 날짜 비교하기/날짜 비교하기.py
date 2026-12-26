def solution(date1, date2):
    for i in range(3):
        if date1[i] != date2[i]:
            if date1[i] > date2[i]:
                return 0
            else:
                return 1
    return 0