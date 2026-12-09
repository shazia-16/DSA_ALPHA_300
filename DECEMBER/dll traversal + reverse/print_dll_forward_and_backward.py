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


def print_dll_forward_and_backward(head: DNode | None) -> None:
    if head is None:
        print("Forward: []")
        print("Backward: []")
        return

    forward_vals = []
    curr = head
    tail = head

    while curr is not None:
        forward_vals.append(str(curr.val))
        tail = curr
        curr = curr.next

    backward_vals = []
    curr = tail
    while curr is not None:
        backward_vals.append(str(curr.val))
        curr = curr.prev

    print("Forward:", " <-> ".join(forward_vals))
    print("Backward:", " <-> ".join(backward_vals))