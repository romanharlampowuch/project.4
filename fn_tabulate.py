from tabulate import tabulate


def run_tabulate_demo() -> None:
    rows = [
        ["Python", "Високий рівень"],
        ["C", "Системний рівень"],
        ["SQL", "Робота з БД"],
    ]
    print("[tabulate] Таблиця мов:")
    print(tabulate(rows, headers=["Мова", "Призначення"], tablefmt="grid"))