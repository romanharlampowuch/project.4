import json


def run_json_demo() -> None:
    data = {"lab": 4, "files": 16, "status": "ok"}
    print(f"[json] JSON-рядок: {json.dumps(data, ensure_ascii=False)}")