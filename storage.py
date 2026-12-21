import json
from json import JSONDecodeError
from pathlib import Path

def save_result(file_name: Path, result: dict) -> None:
    """Save result as readable JSON"""
    text = json.dumps(result, indent=2)
    file_name.write_text(text)

def to_num(text: str) -> int|None:
    try:
        return int(text)
    except (ValueError, TypeError):
        return None

def load_result(file_path: Path) -> dict|None:
    """Return saved data or None in case of file missing or invalid json"""
    try:
        loaded_text = file_path.read_text()
        return json.loads(loaded_text)
    except (FileNotFoundError, JSONDecodeError):
        return None

if __name__ == "__main__":
    # Path("missing.json").read_text()
    # FileNotFoundError: [Errno 2] No such file or directory: 'missing.json'
    # json.loads("{oops")
    # json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)

    good = Path("test_good.json")
    save_result(good, {"skills":["Java", "Rag"]})
    bad = Path("test_bad.json")
    bad.write_text("{oops")

    assert load_result(good) == {"skills":["Java", "Rag"]}
    assert load_result(bad) is None
    assert load_result(Path("none.json")) is None

    good.unlink()
    bad.unlink()
    print("All Passed")