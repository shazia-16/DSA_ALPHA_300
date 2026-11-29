def _expand(s: str, left: int, right: int) -> tuple[int, int]:
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return left + 1, right - 1


def longest_palindrome(s: str) -> str:
    if len(s) == 0:
        return ""

    best_start = 0
    best_end = 0

    for i in range(len(s)):
        l1, r1 = _expand(s, i, i)
        if r1 - l1 > best_end - best_start:
            best_start, best_end = l1, r1

        l2, r2 = _expand(s, i, i + 1)
        if r2 - l2 > best_end - best_start:
            best_start, best_end = l2, r2

    chars = []
    for idx in range(best_start, best_end + 1):
        chars.append(s[idx])
    return "".join(chars)