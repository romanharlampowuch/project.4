import requests


def run_requests_demo() -> None:
    url = "https://httpbin.org/get"
    try:
        response = requests.get(url, timeout=5)
        print(f"[requests] Запит до {url} -> статус: {response.status_code}")
    except requests.RequestException as err:
        print(f"[requests] Помилка запиту: {err}")