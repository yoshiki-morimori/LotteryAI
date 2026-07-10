from collections import Counter


def digit_frequency(numbers):
    """
    数字0〜9の出現回数
    """

    counter = Counter()

    for num in numbers:
        counter.update(num)

    return counter


def total_analysis(numbers):
    """
    各回の合計値
    """

    totals = []

    for num in numbers:
        total = sum(map(int, num))
        totals.append(total)

    return totals


def odd_even_analysis(numbers):
    """
    奇数・偶数比率
    """

    odd = 0
    even = 0

    for num in numbers:
        for d in num:
            if int(d) % 2 == 0:
                even += 1
            else:
                odd += 1

    return {
        "odd": odd,
        "even": even
    }