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


def delete_given_dnode(node: DNode | None) -> DNode | None:
    if node is None:
        return None

    prev_node = node.prev
    next_node = node.next

    if prev_node is not None:
        prev_node.next = next_node
    if next_node is not None:
        next_node.prev = prev_node

    node.prev = None
    node.next = None

    # Returns the new head if `node` was the head; if `node` was not the head,
    # walk backward or keep your external `head` reference.
    if prev_node is None:
        return next_node

    curr = prev_node
    while curr.prev is not None:
        curr = curr.prev
    return curr


class SNode:
    def __init__(self, val: int = 0, next_node: "SNode | None" = None):
        self.val = val
        self.next = next_node


def delete_given_snode_non_tail(node: SNode | None) -> None:
    if node is None or node.next is None:
        return
    nxt = node.next
    node.val = nxt.val
    node.next = nxt.next
    nxt.next = None