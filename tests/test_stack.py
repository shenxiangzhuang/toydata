import pytest

from toydata.Stack import ArrayStack, LinkedStack
from toydata.utils import Empty


class TestArrayStack:
    def test_push(self) -> None:
        s = ArrayStack()
        s.push(1)
        assert s.top() == 1
        s.push(2)
        assert s.top() == 2

    def test_pop(self) -> None:
        s = ArrayStack()
        s.push(1)
        assert s.pop() == 1
        s.push(2)
        s.push(3)
        s.pop()
        assert s.top() == 2


class TestLinkedStack:
    def test_push(self) -> None:
        s = LinkedStack()
        s.push(1)
        assert s.top() == 1
        s.push(2)
        assert s.top() == 2

    def test_pop(self) -> None:
        s = LinkedStack()
        s.push(1)
        assert s.pop() == 1
        s.push(2)
        s.push(3)
        s.pop()
        assert s.top() == 2


@pytest.mark.parametrize("factory", [ArrayStack, LinkedStack])
def test_stack_boundaries(factory) -> None:
    stack = factory()
    assert "|" in str(stack)
    for operation in (stack.top, stack.pop):
        with pytest.raises(Empty):
            operation()
    for value in [None, 1, 2]:
        stack.push(value)
    assert "2" in str(stack)
    assert [stack.pop() for _ in range(3)] == [2, 1, None]
    assert stack.is_empty()
