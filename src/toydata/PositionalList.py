from collections.abc import Iterator
from typing import cast

from toydata.LinkedLists import _DoubleNode, _DoublyLinkedBase


class PositionalList[T](_DoublyLinkedBase[T]):
    """A sequential container of elements allowing positional access"""

    # Nested class
    class Position[U]:
        """A abstraction representing the location of a single element"""

        def __init__(self, container: PositionalList[U], node: _DoubleNode[U]) -> None:
            """Construct should not be invoked by user"""
            self._container = container
            self._node = node

        def element(self) -> U:
            """Return the element store at this Position"""
            return cast(U, self._node._element)

        def __eq__(self, other: object) -> bool:
            """Return True if other is a Position representing the same
            location"""
            return isinstance(other, PositionalList.Position) and other._node is self._node

        def __ne__(self, other: object) -> bool:
            """Return True if other does not represent the same location"""
            return not (self == other)

    # utility method
    def _validate(self, p: Position[T] | None) -> _DoubleNode[T]:
        """Return position's node, or raise appropriate error if invalid"""
        if not isinstance(p, PositionalList.Position):
            raise TypeError("P must be proper Position type")
        if p._container is not self:
            raise ValueError("p does not belong to this container")
        # convention for depreated nodes
        if p._node._deleted:
            raise ValueError("p is no longer valid")
        return p._node

    def _make_position(self, node: _DoubleNode[T]) -> Position[T] | None:
        """Return Position instance for given nodee(or None if sentinel)"""
        # boundary violation
        if node is self._header or node is self._tailer:
            return None
        # legitimate position
        else:
            return PositionalList.Position[T](self, node)

    # Accessors
    def first(self) -> Position[T] | None:
        """Return the first Position in the list(or None if list is empty)"""
        return self._make_position(self._header._next)

    def last(self) -> Position[T] | None:
        """Return the last Position in the list(or None if list is empty)"""
        return self._make_position(self._tailer._prev)

    def before(self, p: Position[T]) -> Position[T] | None:
        """Return the Position just before Position p
        (or None if p is first)"""
        node = self._validate(p)
        return self._make_position(node._prev)

    def after(self, p: Position[T]) -> Position[T] | None:
        """Return the Position just after Position p
        (or None if p is last)"""
        node = self._validate(p)
        return self._make_position(node._next)

    def __iter__(self) -> Iterator[T]:
        """Generate a forward iteration of the elements of the list"""
        cursor = self.first()
        while cursor is not None:
            yield cursor.element()
            cursor = self.after(cursor)

    # mutators
    def _insert_between(self, e: T, predecessor: _DoubleNode[T], successor: _DoubleNode[T]) -> Position[T]:
        """Add element between exsiting nodes and return new Position"""
        node = super()._insert_node(e, predecessor, successor)
        return PositionalList.Position[T](self, node)

    def add_first(self, e: T) -> Position[T]:
        """Insert element e at the front of the list and return new Pos"""
        return self._insert_between(e, self._header, self._header._next)

    def add_last(self, e: T) -> Position[T]:
        """Insert element e at the back of the list and return new Pos"""
        return self._insert_between(e, self._tailer._prev, self._tailer)

    def add_before(self, p: Position[T], e: T) -> Position[T]:
        """Insert element e into list before Position p and return new Pos"""
        original = self._validate(p)
        return self._insert_between(e, original._prev, original)

    def add_after(self, p: Position[T], e: T) -> Position[T]:
        """Insert element e into list after Position p and return new Pos"""
        original = self._validate(p)
        return self._insert_between(e, original, original._next)

    def delete(self, p: Position[T]) -> T:
        """Remove and return the element at Position p"""
        original = self._validate(p)
        return self._delete_node(original)

    def replace(self, p: Position[T], e: T) -> T:
        """Replace the element at Position p with e.
        Return the element formerly at Position p"""
        original = self._validate(p)
        old_value = cast(T, original._element)
        original._element = e
        return old_value
