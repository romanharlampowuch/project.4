import emoji


def run_emoji_demo() -> None:
    text = emoji.emojize("Готово до здачі :check_mark_button: Код працює :rocket:", language="alias")
    print(f"[emoji] {text}")