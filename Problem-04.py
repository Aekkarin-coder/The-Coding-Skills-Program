def calculate_sum_and_averange() -> None:
    result = []
    for i in range (5):
        nums = float(input(f"Enter number {i+1} : "))
        result.append(nums)
    return f"Sum : {sum(result):.2f}\nAverage : {(sum(result))/5:.2f}"
print(calculate_sum_and_averange())