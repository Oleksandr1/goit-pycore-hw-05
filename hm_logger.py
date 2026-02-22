# Розробіть Python-скрипт для аналізу файлів логів. Скрипт повинен уміти читати лог-файл, 
# переданий як аргумент командного рядка, і виводити статистику за рівнями логування: 
# наприклад, INFO, ERROR, DEBUG. Також користувач може вказати рівень логування як другий аргумент командного рядка,
#  щоб отримати всі записи цього рівня.
# Файли логів — це файли, що містять записи про події, які відбулися в операційній системі, 
# програмному забезпеченні або інших системах. Вони допомагають відстежувати й 
# аналізувати поведінку системи, виявляти та діагностувати проблеми.

import sys
from collections import defaultdict


def parse_log_line(line: str) -> dict:
    """
    Парсить один рядок лог-файлу.
    """
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        raise ValueError("Incorrect log format")

    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3],
    }


def load_logs(file_path: str) -> list:
    """
    Завантажує лог-файл та повертає список словників.
    """
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            logs = [parse_log_line(line) for line in file]
    except FileNotFoundError:
        print("File not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Фільтрує логи за рівнем.
    """
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    """
    Підраховує кількість записів за рівнем логування.
    """
    counts = defaultdict(int)
    for log in logs:
        counts[log["level"]] += 1
    return counts


def display_log_counts(counts: dict) -> None:
    """
    Виводить таблицю статистики.
    """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<16} | {count}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <logfile> [level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)

    display_log_counts(counts)

    if level:
        filtered = filter_logs_by_level(logs, level)
        print(f"\nДеталі логів для рівня '{level.upper()}':")
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()