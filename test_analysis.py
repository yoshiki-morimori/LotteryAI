from engine.loader import load_numbers4
from engine.analyzer import (
    digit_frequency,
    total_analysis,
    odd_even_analysis
)


df = load_numbers4("data/numbers4.csv")

numbers = df["number"].tolist()


print("データ")
print(numbers)

print()

print("出現回数")
print(digit_frequency(numbers))

print()

print("合計")
print(total_analysis(numbers))

print()

print("奇偶")
print(odd_even_analysis(numbers))