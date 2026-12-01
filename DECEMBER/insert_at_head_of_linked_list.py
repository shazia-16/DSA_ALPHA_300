class Node:
    def __init__(self, val: int = 0, next_node: "Node | None" = None):
        self.val = val
        self.next = next_node


def insert_at_head(head: Node | None, val: int) -> Node:
    new_node = Node(val, head)
    return new_node