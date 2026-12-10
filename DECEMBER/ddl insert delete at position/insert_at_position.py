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


def insert_at_position_dll(head: DNode | None, pos: int, val: int) -> DNode | None:
    new_node = DNode(val, None, None)

    if pos <= 0 or head is None:
        new_node.next = head
        if head is not None:
            head.prev = new_node
        return new_node

    curr = head
    idx = 0
    while idx < pos - 1 and curr.next is not None:
        curr = curr.next
        idx += 1

    next_node = curr.next
    new_node.prev = curr
    new_node.next = next_node
    curr.next = new_node

    if next_node is not None:
        next_node.prev = new_node

    return head