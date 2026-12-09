class DNode:
    def __init__(
        self,
        val: int = 0,
        prev_node: "DNode | None" = None,
        next_node: "DNode | None" = None,
    ):
        self.val = val
        self.prev = prev_node
        self.next = next_node


def reverse_dll(head: DNode | None) -> DNode | None:
    curr = head
    new_head = None

    while curr is not None:
        old_next = curr.next
        curr.next = curr.prev
        curr.prev = old_next
        new_head = curr
        curr = old_next

    return new_head