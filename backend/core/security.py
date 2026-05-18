import base64


def encode_cursor(value: int) -> str:
    return base64.b64encode(str(value).encode()).decode()


def decode_cursor(cursor_str: str) -> int | None:
    try:
        return int(base64.b64decode(cursor_str.encode()).decode())
    except Exception:
        return None
