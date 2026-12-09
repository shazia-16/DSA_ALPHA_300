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


def delete_nth_from_end_dll(head: DNode | None, n: int) -> DNode | None:
    if head is None or n <= 0:
        return head

    lead: DNode | None = head
    steps = 0
    while steps < n and lead is not None:
        lead = lead.next
        steps += 1

    # If n equals the length of the list, remove the current head.
    if lead is None:
        new_head = head.next
        if new_head is not None:
            new_head.prev = None
        return new_head

    target: DNode | None = head
    while lead is not None and target is not None:
        lead = lead.next
        target = target.next

    if target is not None:
        prev_node = target.prev
        next_node = target.next

        if prev_node is not None:
            prev_node.next = next_node
        if next_node is not None:
            next_node.prev = prev_node

    return head