class Node:
    def __init__(self, val: int = 0, next_node: "Node | None" = None):
        self.val = val
        self.next = next_node


def count_nodes(head: Node | None) -> int:
    count = 0
    curr = head
    while curr is not None:
        count += 1
        curr = curr.next
    return count