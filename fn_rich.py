from rich.console import Console
from rich.panel import Panel


def run_rich_demo() -> None:
    console = Console()
    console.print(Panel("[bold cyan]Привіт із бібліотеки rich![/bold cyan]", title="Rich Demo"))