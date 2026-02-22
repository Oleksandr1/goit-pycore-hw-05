# Необхідно створити функцію generator_numbers, яка буде аналізувати текст, 
# ідентифікувати всі дійсні числа, що вважаються частинами доходів, 
# і повертати їх як генератор. Дійсні числа в тексті записані без помилок, 
# чітко відокремлені пробілами з обох боків. Також потрібно реалізувати функцію sum_profit, 
# яка буде використовувати generator_numbers для підсумовування цих чисел і розрахунку загального прибутку.

import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    pattern = r"\b\d+\.\d+\b"

    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими "
        "надходженнями 27.45 і 324.00 доларів."
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # 1351.46