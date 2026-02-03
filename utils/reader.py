import csv
import sys
from typing import List, Dict, Any

def load_data_from_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    combined_data = []
    for path in file_paths:
        try:
            with open(path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                combined_data.extend(list(reader))
        except FileNotFoundError:
            print(f"Ошибка файл '{path}' не найден.")
            sys.exit(1)
        except Exception as e:
            print(f"Ошибка чтения '{path}': {e}")
            sys.exit(1)
    return combined_data
