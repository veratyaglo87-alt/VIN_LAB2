import re
from pathlib import Path

VIN_PATTERN = re.compile(r"^[A-HJ-NPR-Z0-9]{17}$", re.IGNORECASE)

def is_valid_vin(value: str) -> bool:
    return bool(VIN_PATTERN.fullmatch(value.strip()))

def find_vins(text: str) -> list[str]:
    return [match.group().upper() for match in re.finditer(r"(?<![A-Z0-9])[A-HJ-NPR-Z0-9]{17}(?![A-Z0-9])", text, re.IGNORECASE)]

def find_in_file(path: Path) -> list[str]:
    return find_vins(path.read_text(encoding="utf-8"))

def check_one(value: str) -> str:
    return "VIN синтаксически корректен" if is_valid_vin(value) else "Формат VIN некорректен"

import requests

def find_on_url(url: str) -> list[str]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return find_vins(response.text)

def main() -> None:
    choice = input("1 — проверить VIN, 2 — файл, 3 — URL: ").strip()
    try:
        if choice == "1":
            print(check_one(input("Введите VIN: ")))
        elif choice == "2":
            path = Path(input("Путь к файлу: ").strip())
            print("Найдено:", *find_in_file(path), sep="\n")
        elif choice == "3":
            print("Найдено:", *find_on_url(input("URL: ").strip()), sep="\n")
        else:
            print("Выбери 1, 2 или 3.")
    except (OSError, requests.RequestException, UnicodeError) as error:
        print(f"Не удалось выполнить поиск: {error}")

if __name__ == "__main__":
    main()
