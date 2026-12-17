from colorama import Fore, Style, init


def run_colorama_demo() -> None:
    init(autoreset=True)
    print(f"{Fore.GREEN}[colorama] Успішне повідомлення зеленим кольором{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[colorama] Попередження жовтим кольором{Style.RESET_ALL}")