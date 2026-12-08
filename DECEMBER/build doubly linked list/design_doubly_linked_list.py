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


class MyDoublyLinkedList:
    def __init__(self):
        self.head: DNode | None = None
        self.tail: DNode | None = None
        self.size: int = 0

    def _node_at(self, index: int) -> DNode | None:
        if index < 0 or index >= self.size:
            return None

        if index <= self.size // 2:
            curr = self.head
            step = 0
            while step < index and curr is not None:
                curr = curr.next
                step += 1
            return curr

        curr = self.tail
        step = self.size - 1
        while step > index and curr is not None:
            curr = curr.prev
            step -= 1
        return curr

    def get(self, index: int) -> int:
        node = self._node_at(index)
        return node.val if node is not None else -1

    def add_at_head(self, val: int) -> None:
        new_node = DNode(val, None, self.head)
        if self.head is not None:
            self.head.prev = new_node
        else:
            self.tail = new_node
        self.head = new_node
        self.size += 1

    def add_at_tail(self, val: int) -> None:
        new_node = DNode(val, self.tail, None)
        if self.tail is not None:
            self.tail.next = new_node
        else:
            self.head = new_node
        self.tail = new_node
        self.size += 1

    def add_at_index(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        if index == 0:
            self.add_at_head(val)
            return
        if index == self.size:
            self.add_at_tail(val)
            return

        curr = self._node_at(index)
        if curr is not None:
            prev_node = curr.prev
            new_node = DNode(val, prev_node, curr)
            if prev_node is not None:
                prev_node.next = new_node
            curr.prev = new_node
            self.size += 1

    def delete_at_index(self, index: int) -> None:
        target = self._node_at(index)
        if target is None:
            return

        prev_node = target.prev
        next_node = target.next

        if prev_node is not None:
            prev_node.next = next_node
        else:
            self.head = next_node

        if next_node is not None:
            next_node.prev = prev_node
        else:
            self.tail = prev_node

        self.size -= 1