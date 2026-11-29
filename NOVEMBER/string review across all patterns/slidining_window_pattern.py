def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    best = 0

    for right in range(len(s)):
        ch = s[right]
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right

        window_len = right - left + 1
        if window_len > best:
            best = window_len

    return best