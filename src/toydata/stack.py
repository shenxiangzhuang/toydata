from toydata.linkedlists import Singlellist
from toydata.utils import Empty


class ArrayStack[T]:
    """
    LIFO Stack implementation using Python list as underlying storage.
    """

    def __init__(self) -> None:
        """Create and empty stack.
        Space Complexity: O(n)
        """
        self._data: list[T] = []

    def __len__(self) -> int:
        """Return the number of elements in the stack.
        Time Complexity: O(1)
        """
        return len(self._data)

    def __str__(self) -> str:
        """
        Show the stack properly.
        Time Complexity: O(n)
        """
        if self.is_empty():
            s1 = "| " + "".center(5) + " |" + "\n"
            s2 = "-" * 9
            return s1 + s2
        else:
            s = []
            for i in range(len(self._data) - 1, -1, -1):
                ele = self._data[i]
                s1 = "| " + ele.__repr__().center(5) + " |" + "\n"
                s2 = "-" * 9 + "\n"
                s.append(s1 + s2)
            return "".join(s)

    def is_empty(self) -> bool:
        """Return True if the stack is empty
        Time Complexity: O(1)
        """
        return len(self._data) == 0

    def push(self, e: T) -> None:
        """Add element to the top of the stack
        Time Complexity: O(1)*
        Note: "*" in here means amortization
        """
        self._data.append(e)

    def top(self) -> T:
        """
        Return (but not remove) at the top of the stack.
        Raise Empty exception if the stack in empty.
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise Empty("Stack in empty!")
        return self._data[-1]

    def pop(self) -> T:
        """
        Remove and return the element from the top of the stack(LIFO)
        Raise Empty exception if the stack is empty.
        Time Complexity: O(1)*
        """
        if self.is_empty():
            raise Empty("Stack is empty!")
        return self._data.pop()


class LinkedStack[T]:
    """
    LIFO Stack implementation using a singly linked list.
    """

    def __init__(self) -> None:
        """Create and empty stack."""
        self._data = Singlellist[T]()

    def __len__(self) -> int:
        """Return the number of elements in the stack.
        Time Complexity: O(1)
        """
        return len(self._data)

    def __str__(self) -> str:
        """
        Show the stack properly.
        Time Complexity: O(n)
        """
        if self.is_empty():
            s1 = "| " + "".center(5) + " |" + "\n"
            s2 = "-" * 9
            return s1 + s2
        else:
            s = []
            for ele in self._data:
                s1 = "| " + ele.__repr__().center(5) + " |" + "\n"
                s2 = "-" * 9 + "\n"
                s.append(s1 + s2)
            return "".join(s)

    def is_empty(self) -> bool:
        """Return True if the stack is empty
        Time Complexity: O(1)
        """
        return len(self._data) == 0

    def push(self, e: T) -> None:
        """Add element to the top of the stack
        Time Complexity: O(1)
        """
        self._data.add_first(e)

    def top(self) -> T:
        """
        Return (but not remove) at the top of the stack.
        Raise Empty exception if the stack in empty.
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise Empty("Stack in empty!")
        assert self._data.head is not None
        return self._data.head.value

    def pop(self) -> T:
        """
        Remove and return the element from the top of the stack(LIFO)
        Raise Empty exception if the stack is empty.
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise Empty("Stack is empty!")
        assert self._data.head is not None
        ele = self._data.head.value
        self._data.remove_first()
        return ele
