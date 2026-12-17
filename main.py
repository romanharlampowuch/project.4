from fn_requests import run_requests_demo
from fn_colorama import run_colorama_demo
from fn_rich import run_rich_demo
from fn_tabulate import run_tabulate_demo
from fn_pyfiglet import run_pyfiglet_demo
from fn_emoji import run_emoji_demo
from fn_faker import run_faker_demo
from fn_qrcode import run_qrcode_demo
from fn_validators import run_validators_demo
from fn_humanize import run_humanize_demo

from fn_math import run_math_demo
from fn_random import run_random_demo
from fn_datetime import run_datetime_demo
from fn_os import run_os_demo
from fn_json import run_json_demo


def main() -> None:
    actions = {
        "1": ("requests (HTTP статус)", run_requests_demo),
        "2": ("colorama (кольоровий текст)", run_colorama_demo),
        "3": ("rich (таблиця/панель)", run_rich_demo),
        "4": ("tabulate (форматування таблиці)", run_tabulate_demo),
        "5": ("pyfiglet (ASCII-текст)", run_pyfiglet_demo),
        "6": ("emoji (емодзі)", run_emoji_demo),
        "7": ("faker (тестові дані)", run_faker_demo),
        "8": ("qrcode (QR в консолі)", run_qrcode_demo),
        "9": ("validators (перевірка URL)", run_validators_demo),
        "10": ("humanize (людинозрозумілий розмір)", run_humanize_demo),
        "11": ("math (квадратний корінь)", run_math_demo),
        "12": ("random (випадкове число)", run_random_demo),
        "13": ("datetime (поточна дата і час)", run_datetime_demo),
        "14": ("os (поточна директорія)", run_os_demo),
        "15": ("json (серіалізація словника)", run_json_demo),
    }

    while True:
        print("\n=== ЛАБА 4: МЕНЮ ДЕМОНСТРАЦІЇ ===")
        for key, (title, _) in actions.items():
            print(f"{key}. {title}")
        print("a. Запустити всі 15 функцій по черзі")
        print("0. Вихід")

        choice = input("Оберіть пункт: ").strip().lower()
        if choice == "0":
            print("Вихід із програми.")
            break
        elif choice == "a":
            for _, (_, func) in actions.items():
                print("-" * 40)
                func()
        elif choice in actions:
            print("-" * 40)
            actions[choice][1]()
        else:
            print("Невірний вибір.")


if __name__ == "__main__":
    main()