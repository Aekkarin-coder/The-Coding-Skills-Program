def find_multiples_of_three_and_four(start: int,end: int) -> list:
    if not(0 <= start <= 1000 and 0 <= end <= 1000):
        raise ValueError("start and end must be in 0 - 1000")
    if start > end:
        raise ValueError("start must not more than end")
    result = []
    for i in range (start,end+1):
        if i % 3 == 0 and i % 4 == 0:
            result.append(i)
    return result
print(find_multiples_of_three_and_four(10, 50))