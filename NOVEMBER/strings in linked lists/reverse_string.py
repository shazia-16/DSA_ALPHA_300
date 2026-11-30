def reverse_string(chars: list[str]) -> list[str]:
    left = 0
    right = len(chars) - 1

    while left < right:
        temp = chars[left]
        chars[left] = chars[right]
        chars[right] = temp
        left += 1
        right -= 1

    return chars