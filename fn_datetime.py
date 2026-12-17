from datetime import datetime


def run_datetime_demo() -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[datetime] Поточна дата і час: {now}")