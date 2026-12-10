"""Singly and doubly linked lists with explicit nodes."""

from collections.abc import Iterable, Iterator
from typing import cast

from toydata.utils import Empty


class Node[T]:
    """A node in a singly linked list."""

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: Node[T] | None = None

    def __str__(self) -> str:
        return f"Node({self.value})"


class Singlellist[T]:
    """A singly linked list; indexed access and tail removal take O(n)."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self.head: Node[T] | None = None
        self.tail: Node[T] | None = None
        self.size = 0
        if items is not None:
            for item in items:
                self.add_last(item)

    def __len__(self) -> int:
        return self.size

    def _nodes(self) -> Iterator[Node[T]]:
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def __iter__(self) -> Iterator[T]:
        for node in self._nodes():
            yield node.value

    def __str__(self) -> str:
        return f"SLL{list(self)}"

    def __contains__(self, value: object) -> bool:
        return any(node.value == value for node in self._nodes())

    def _at(self, index: int) -> Node[T]:
        if not 0 <= index < self.size:
            raise IndexError("Index out of range")
        node = self.head
        for _ in range(index):
            assert node is not None
            node = node.next
        assert node is not None
        return node

    def __getitem__(self, index: int) -> T:
        return self._at(index).value

    def __setitem__(self, index: int, val: T) -> None:
        self._at(index).value = val

    def is_empty(self) -> bool:
        return self.size == 0

    def add_first(self, value: T) -> None:
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, value: T) -> None:
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def _find(self, value: object) -> Node[T]:
        for node in self._nodes():
            if node.value == value:
                return node
        raise ValueError(f"{value!r} not in list")

    def insert_after(self, pos_value: T, insert_value: T) -> None:
        previous = self._find(pos_value)
        node = Node(insert_value)
        node.next = previous.next
        previous.next = node
        if self.tail is previous:
            self.tail = node
        self.size += 1

    def remove_first(self) -> Node[T]:
        """Remove and return the head node in O(1)."""
        node = self.head
        if node is None:
            raise Empty("The single linked list is empty")
        self.head = node.next
        if self.head is None:
            self.tail = None
        node.next = None
        self.size -= 1
        return node

    def remove_last(self) -> Node[T]:
        """Remove and return the tail node in O(n)."""
        if self.size <= 1:
            return self.remove_first()
        previous = self._at(self.size - 2)
        node = previous.next
        assert node is not None
        previous.next = None
        self.tail = previous
        self.size -= 1
        return node

    def remove(self, val: T) -> None:
        previous = None
        for node in self._nodes():
            if node.value == val:
                if previous is None:
                    self.remove_first()
                else:
                    previous.next = node.next
                    if node is self.tail:
                        self.tail = previous
                    self.size -= 1
                return
            previous = node
        raise ValueError(f"{val!r} not in list")

    def remove_all(self, val: T) -> None:
        """Remove matching nodes in one O(n) pass."""
        previous = None
        node = self.head
        while node is not None:
            following = node.next
            if node.value == val:
                if previous is None:
                    self.head = following
                else:
                    previous.next = following
                if node is self.tail:
                    self.tail = previous
                self.size -= 1
            else:
                previous = node
            node = following

    def change(self, old_val: T, new_val: T) -> None:
        self._find(old_val).value = new_val

    def change_all(self, old_val: T, new_val: T) -> None:
        for node in self._nodes():
            if node.value == old_val:
                node.value = new_val

    def search(self, value: object) -> bool:
        return value in self


class _DoubleNode[T]:
    """Sentinels have no value; live nodes always store a T."""

    def __init__(self, element: T | None = None) -> None:
        self._element = element
        self._prev: _DoubleNode[T] = self
        self._next: _DoubleNode[T] = self
        self._deleted = False

    def __str__(self) -> str:
        return str(self._element)


class _DoublyLinkedBase[T]:
    """Shared sentinel links for lists, deques and positional lists."""

    def __init__(self) -> None:
        self._header = _DoubleNode[T]()
        self._tailer = _DoubleNode[T]()
        self._header._next = self._tailer
        self._tailer._prev = self._header
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def _insert_node(self, e: T, predecessor: _DoubleNode[T], successor: _DoubleNode[T]) -> _DoubleNode[T]:
        node = _DoubleNode[T](e)
        node._prev, node._next = predecessor, successor
        predecessor._next = successor._prev = node
        self._size += 1
        return node

    def _delete_node(self, node: _DoubleNode[T]) -> T:
        if node is self._header or node is self._tailer or node._deleted:
            raise ValueError("Cannot delete sentinel or deleted node")
        node._prev._next = node._next
        node._next._prev = node._prev
        self._size -= 1
        value = cast(T, node._element)
        node._deleted = True
        node._prev = node._next = node
        node._element = None
        return value


class Doublellist[T](_DoublyLinkedBase[T]):
    """Doubly linked list with O(1) operations at both ends."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        super().__init__()
        if items is not None:
            for item in items:
                self.add_last(item)

    def _nodes(self) -> Iterator[_DoubleNode[T]]:
        node = self._header._next
        while node is not self._tailer:
            yield node
            node = node._next

    def __iter__(self) -> Iterator[T]:
        for node in self._nodes():
            yield cast(T, node._element)

    def __str__(self) -> str:
        return "->".join(["Header", *(str(value) for value in self), "Tailer"])

    def __contains__(self, val: object) -> bool:
        return any(value == val for value in self)

    def first(self) -> T:
        if self.is_empty():
            raise Empty("The list is empty")
        return cast(T, self._header._next._element)

    def last(self) -> T:
        if self.is_empty():
            raise Empty("The list is empty")
        return cast(T, self._tailer._prev._element)

    def add_first(self, e: T) -> None:
        self._insert_node(e, self._header, self._header._next)

    def add_last(self, e: T) -> None:
        self._insert_node(e, self._tailer._prev, self._tailer)

    def _find(self, value: object) -> _DoubleNode[T]:
        for node in self._nodes():
            if node._element == value:
                return node
        raise ValueError(f"{value!r} not in list")

    def insert_after(self, pos_val: T, ins_val: T) -> None:
        previous = self._find(pos_val)
        self._insert_node(ins_val, previous, previous._next)

    def remove_first(self) -> T:
        self.first()
        return self._delete_node(self._header._next)

    def remove_last(self) -> T:
        self.last()
        return self._delete_node(self._tailer._prev)

    def remove(self, val: T) -> None:
        self._delete_node(self._find(val))

    def remove_all(self, val: T) -> None:
        node = self._header._next
        while node is not self._tailer:
            following = node._next
            if node._element == val:
                self._delete_node(node)
            node = following

    def change(self, old_val: T, new_val: T) -> None:
        self._find(old_val)._element = new_val

    def change_all(self, old_val: T, new_val: T) -> None:
        for node in self._nodes():
            if node._element == old_val:
                node._element = new_val

    def search(self, val: object) -> bool:
        return val in self
