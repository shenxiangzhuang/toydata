import pytest

from toydata.queue import ArrayDeque, ArrayQueue, LinkedDeque, LinkedQueue
from toydata.utils import Empty


class TestArrayQueue:
    def test_init(self) -> None:
        q = ArrayQueue()
        assert q.is_empty()

    def test_is_empty(self) -> None:
        q = ArrayQueue()
        assert q.is_empty()
        q.enqueue(1)
        assert not q.is_empty()

    def test_first(self) -> None:
        q = ArrayQueue()
        q.enqueue(1)
        assert q.first() == 1
        q.enqueue(2)
        assert q.first() == 1

    def test_dequeue(self) -> None:
        q = ArrayQueue()
        q.enqueue(1)
        q.dequeue()
        assert q.is_empty()

    def test_enqueue(self) -> None:
        q = ArrayQueue()
        q.enqueue(1)
        assert q.first() == 1


class TestLinkedQueue:
    def test_init(self) -> None:
        q = LinkedQueue()
        assert q.is_empty()

    def test_is_empty(self) -> None:
        q = LinkedQueue()
        assert q.is_empty()
        q.enqueue(1)
        assert not q.is_empty()

    def test_first(self) -> None:
        q = LinkedQueue()
        q.enqueue(1)
        assert q.first() == 1
        q.enqueue(2)
        assert q.first() == 1

    def test_dequeue(self) -> None:
        q = LinkedQueue()
        q.enqueue(1)
        q.dequeue()
        assert q.is_empty()

    def test_enqueue(self) -> None:
        q = LinkedQueue()
        q.enqueue(1)
        assert q.first() == 1


class TestArrayDeque:
    def test_add_last(self) -> None:
        q = ArrayDeque()
        q.add_last(1)
        assert q.last() == 1

    def test_last(self) -> None:
        q = ArrayDeque()
        q.add_last(1)
        assert q.last() == 1
        q.add_last(2)
        assert q.last() == 2

    def test_delete_last(self) -> None:
        q = ArrayDeque()
        q.add_last(1)
        q.add_last(2)
        q.delete_last()
        assert q.last() == 1

    def test_add_first(self) -> None:
        q = ArrayDeque()
        q.add_first(1)
        q.add_first(0)
        assert q.last() == 1

    def test_first(self) -> None:
        q = ArrayDeque()
        q.add_first(1)
        assert q.first() == 1

    def test_delete_first(self) -> None:
        q = ArrayDeque()
        q.add_last(1)
        q.add_first(0)
        q.delete_first()
        assert q.first() == 1


class TestLinkedDeque:
    def test_first(self) -> None:
        q = LinkedDeque()
        q.insert_first(1)
        assert q.first() == 1
        q.insert_first(2)
        assert q.first() == 2
        q.delete_first()
        assert q.first() == 1

    def test_last(self) -> None:
        q = LinkedDeque()
        q.insert_last(1)
        assert q.last() == 1
        q.insert_last(2)
        assert q.last() == 2
        q.delete_last()
        assert q.last() == 1


@pytest.mark.parametrize("factory", [ArrayQueue, LinkedQueue])
def test_queue_wrap_resize_and_reuse(factory) -> None:
    queue = factory()
    assert queue.is_empty()
    for method in (queue.first, queue.dequeue):
        with pytest.raises(Empty):
            method()
    for value in range(80):
        queue.enqueue(value)
    assert [queue.dequeue() for _ in range(60)] == list(range(60))
    for value in range(80, 140):
        queue.enqueue(value)
    assert [queue.dequeue() for _ in range(80)] == list(range(60, 140))
    queue.enqueue(None)
    assert queue.dequeue() is None
    assert len(queue) == 0


def test_array_queue_display() -> None:
    queue = ArrayQueue[int]()
    assert str(queue) == "Empty Queue"
    queue.enqueue(1)
    assert "->1<-" in str(queue)
    queue.enqueue(2)
    assert "2<-" in str(queue)
    queue.enqueue(3)
    assert "3<-" in str(queue)


@pytest.mark.parametrize("factory", [ArrayDeque, LinkedDeque])
def test_deque_ends_and_empty(factory) -> None:
    deque = factory()
    for method in (deque.first, deque.last, deque.delete_first, deque.delete_last):
        with pytest.raises(Empty):
            method()
    add_first = deque.add_first if isinstance(deque, ArrayDeque) else deque.insert_first
    add_last = deque.add_last if isinstance(deque, ArrayDeque) else deque.insert_last
    for i in range(40):
        add_first(i)
        add_last(-i)
    for i in reversed(range(40)):
        assert deque.delete_first() == i
        assert deque.delete_last() == -i
    assert len(deque) == 0
