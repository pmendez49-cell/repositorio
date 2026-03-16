import math

def calculate_stats(numbers):
    if not numbers:
        return 0, 0
    average = sum(numbers) / len(numbers)
    variance = sum((x - average) ** 2 for x in numbers) / len(numbers)
    std_deviation = math.sqrt(variance)
    return average, std_deviation
