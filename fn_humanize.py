import humanize


def run_humanize_demo() -> None:
    size_bytes = 15728640
    print(f"[humanize] {size_bytes} байт -> {humanize.naturalsize(size_bytes)}")