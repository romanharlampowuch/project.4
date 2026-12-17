import validators


def run_validators_demo() -> None:
    test_url = "https://example.com"
    is_valid = validators.url(test_url)
    print(f"[validators] Чи валідний URL '{test_url}': {bool(is_valid)}")