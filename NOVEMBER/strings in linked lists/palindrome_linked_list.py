class ListNode:
    def __init__(self, val: int = 0, next_node: "ListNode | None" = None):
        self.val = val
        self.next = next_node


def is_palindrome_linked_list(head: ListNode | None) -> bool:
    vals = []
    curr = head
    while curr is not None:
        vals.append(curr.val)
        curr = curr.next

    left = 0
    right = len(vals) - 1
    while left < right:
        if vals[left] != vals[right]:
            return False
        left += 1
        right -= 1

    return True