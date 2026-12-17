from faker import Faker


def run_faker_demo() -> None:
    fake = Faker("uk_UA")
    print(f"[faker] Випадкове ім'я: {fake.name()} | Місто: {fake.city()}")