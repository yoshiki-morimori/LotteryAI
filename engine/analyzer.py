from collections import Counter


def digit_frequency(numbers):

    counter = Counter()

    for num in numbers:
        counter.update(num)

    return counter


def total_analysis(numbers):

    totals = []

    for num in numbers:
        totals.append(
            sum(map(int,num))
        )

    return totals