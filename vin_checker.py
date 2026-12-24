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
