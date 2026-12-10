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


def delete_at_position_dll(head: DNode | None, pos: int) -> DNode | None:
    if head is None or pos < 0:
        return head

    if pos == 0:
        new_head = head.next
        if new_head is not None:
            new_head.prev = None
        head.next = None
        return new_head

    curr = head
    idx = 0
    while idx < pos and curr is not None:
        curr = curr.next
        idx += 1

    if curr is None:
        return head

    prev_node = curr.prev
    next_node = curr.next

    if prev_node is not None:
        prev_node.next = next_node
    if next_node is not None:
        next_node.prev = prev_node

    curr.prev = None
    curr.next = None
    return head