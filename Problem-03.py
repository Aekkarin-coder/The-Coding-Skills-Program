def find_non_multilpes(start: int, end: int) -> list:
    if not(0 <= start <= 1000 and 0 <= end <= 1000):
        raise ValueError("start and end must be in 0 - 1000")
    if start > end:
        raise ValueError("start must not more than end")
    result = []
    for i in range (start,end):
        if i % 3 != 0 and i % 4 != 0 and i % 5 != 0:
            result.append(i)
    return result
print(find_non_multilpes(10, 25))