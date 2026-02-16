
import sys

def is_ascii_uint(tok: str) -> bool:
    if not tok:
        return False
    for ch in tok:
        if ch < '0' or ch > '9':
            return False
    return True

def validate_stream() -> bool:
    data = sys.stdin.buffer
    any_case = False

    while True:
        line = data.readline()
        if line == b"":
            break  # EOF

        # Disallow blank/whitespace-only lines (strict format)
        if line.strip() == b"":
            return False

        try:
            s = line.decode("utf-8", errors="strict").strip()
        except UnicodeDecodeError:
            return False

        parts = s.split()
        if len(parts) != 1 or not is_ascii_uint(parts[0]):
            return False

        n = int(parts[0])
        if not (1 <= n <= 300000):
            return False

        any_case = True
        prev_p = None

        for _ in range(n):
            line = data.readline()
            if line == b"":
                return False
            if line.strip() == b"":
                return False

            try:
                s = line.decode("utf-8", errors="strict").strip()
            except UnicodeDecodeError:
                return False

            parts = s.split()
            if len(parts) != 2:
                return False

            p_tok, c_tok = parts
            if not is_ascii_uint(p_tok):
                return False
            p = int(p_tok)
            if not (1 <= p <= 10**9):
                return False

            if len(c_tok) != 1 or c_tok not in ("R", "G", "B"):
                return False

            if prev_p is not None and p <= prev_p:
                return False
            prev_p = p

    return any_case

def main():
    sys.stdout.write("True" if validate_stream() else "False")

if __name__ == "__main__":
    main()
