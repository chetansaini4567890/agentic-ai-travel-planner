import json
from pathlib import Path


def load_json_file(file_path: Path) -> list:
    """
    Load a JSON file and return its content as a list.

    Args:
        file_path (Path): Path to the JSON file.

    Returns:
        list: Loaded JSON data if valid, else an empty list.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        print(f"Expected a list in {file_path}, but got {type(data).__name__}")
        return []

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return []

    except json.JSONDecodeError:
        print(f"Invalid JSON format in file: {file_path}")
        return []

    except Exception as error:
        print(f"Unexpected error while loading {file_path}: {error}")
        return []