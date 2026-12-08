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


def insert_at_head_dll(
    head: DNode | None, tail: DNode | None, val: int
) -> tuple[DNode, DNode]:
    new_node = DNode(val, None, head)
    if head is not None:
        head.prev = new_node
        return new_node, tail if tail is not None else head
    return new_node, new_node