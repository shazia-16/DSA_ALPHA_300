class Node:
    def __init__(self, val: int = 0, next_node: "Node | None" = None):
        self.val = val
        self.next = next_node


class MyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.size: int = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        curr = self.head
        step = 0
        while step < index and curr is not None:
            curr = curr.next
            step += 1

        return curr.val if curr is not None else -1

    def add_at_head(self, val: int) -> None:
        new_node = Node(val, self.head)
        self.head = new_node
        self.size += 1

    def add_at_tail(self, val: int) -> None:
        new_node = Node(val, None)
        if self.head is None:
            self.head = new_node
            self.size += 1
            return

        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node
        self.size += 1

    def add_at_index(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        if index == 0:
            self.add_at_head(val)
            return

        prev = self.head
        step = 0
        while step < index - 1 and prev is not None:
            prev = prev.next
            step += 1

        if prev is not None:
            new_node = Node(val, prev.next)
            prev.next = new_node
            self.size += 1

    def delete_at_index(self, index: int) -> None:
        if index < 0 or index >= self.size or self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            self.size -= 1
            return

        prev = self.head
        step = 0
        while step < index - 1 and prev is not None:
            prev = prev.next
            step += 1

        if prev is not None and prev.next is not None:
            prev.next = prev.next.next
            self.size -= 1