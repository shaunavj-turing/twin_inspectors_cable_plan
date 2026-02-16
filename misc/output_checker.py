
import os
import re
from typing import Tuple, List, Optional


def _fail(msg: str) -> Tuple[bool, str]:
    return False, msg


def _normalize_newlines(s: str) -> str:
    """Convert CRLF/CR newlines to LF for consistent checks."""
    s = s.replace("\r\n", "\n")
    s = s.replace("\r", "\n")
    return s


def _strip_at_most_one_trailing_lf(s: str) -> Tuple[str, bool]:
    """
    Allow at most one trailing '\n' at EOF.
    Returns (stripped, ok). If more than one trailing '\n', ok=False.
    """
    if s.endswith("\n"):
        s2 = s[:-1]
        if s2.endswith("\n"):
            return s, False
        return s2, True
    return s, True


def _parse_input(input_text: str) -> Tuple[bool, str, Optional[int], Optional[List[int]]]:
    """
    Parse and validate the input format/constraints (single test case):
      n
      p_i c_i   for i=1..n
    Returns (ok, reason, n, positions).
    """
    # Token-based parsing, permissive about whitespace in input.
    tokens = input_text.strip().split()
    if not tokens:
        return False, "Input: empty", None, None

    idx = 0
    try:
        n = int(tokens[idx])
    except Exception:
        return False, "Input: first token is not an integer n", None, None
    idx += 1

    if not (1 <= n <= 300000):
        return False, f"Input: n={n} out of range [1..300000]", None, None

    need = 2 * n
    have = len(tokens) - idx
    if have != need:
        return False, f"Input: expected {need} tokens for {n} towers (p_i and c_i), got {have}", None, None

    pos: List[int] = []
    prev_p: Optional[int] = None
    for i in range(1, n + 1):
        try:
            p = int(tokens[idx])
        except Exception:
            return False, f"Input: p_{i} is not an integer", None, None
        idx += 1

        c = tokens[idx]
        idx += 1

        if not (1 <= p <= 10**9):
            return False, f"Input: p_{i}={p} out of range [1..1e9]", None, None
        if prev_p is not None and p <= prev_p:
            return (
                False,
                f"Input: positions not strictly increasing at i={i} (p_{i-1}={prev_p}, p_{i}={p})",
                None,
                None,
            )
        if c not in ("R", "G", "B"):
            return False, f"Input: c_{i} must be one of R/G/B, got {c!r}", None, None

        pos.append(p)
        prev_p = p

    return True, "OK", n, pos


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    # Parse/validate input (single test case; statement provides no T)
    ok_in, reason_in, n, pos = _parse_input(input_text)
    if not ok_in:
        return _fail(reason_in)
    assert n is not None and pos is not None

    # Normalize newline styles (accept Windows/Mac line endings).
    out_raw = _normalize_newlines(output_text)

    # Allow at most one trailing newline at EOF.
    out, ok_nl = _strip_at_most_one_trailing_lf(out_raw)
    if not ok_nl:
        return _fail("Case 1: output has more than one trailing newline at EOF")

    if out == "":
        return _fail("Case 1: output is empty; expected one integer")

    # No other newlines allowed (must be single line after optional trailing newline).
    if "\n" in out:
        return _fail("Case 1: output has multiple lines; expected exactly one integer on one line")

    # Strict whitespace: no leading/trailing spaces/tabs and no internal whitespace.
    if out != out.strip():
        return _fail("Case 1: leading/trailing whitespace is not allowed")
    if any(ch.isspace() for ch in out):
        return _fail("Case 1: output must be exactly one integer token (no spaces or tabs)")

    # One integer.
    if not re.fullmatch(r"[+-]?\d+", out):
        return _fail(f"Case 1: expected one integer, got {out!r}")

    try:
        ans = int(out)
    except Exception:
        return _fail("Case 1: integer could not be parsed")

    # Basic necessary constraints for any feasible cost.
    if ans < 0:
        return _fail(f"Case 1: answer must be non-negative, got {ans}")

    # Upper bound for any tree on a line:
    # each edge length <= span, and there are exactly n-1 edges in any tree.
    span = (pos[-1] - pos[0]) if n >= 2 else 0
    max_possible_tree_cost = (n - 1) * span
    if ans > max_possible_tree_cost:
        return _fail(
            f"Case 1: answer {ans} exceeds maximum possible total cost for any tree: "
            f"(n-1)*span = {n-1}*{span} = {max_possible_tree_cost}"
        )

    # Cannot validate feasibility/optimality from cost alone without solving.
    return True, "OK"


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        raise SystemExit("Environment variables INPUT_PATH and OUTPUT_PATH must be set")

    with open(in_path, "r", encoding="utf-8") as f:
        input_text_ = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text_ = f.read()

    ok, _reason = check(input_text_, output_text_)
    print("True" if ok else "False")
