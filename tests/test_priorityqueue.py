import pytest
from hypothesis import given
from hypothesis import strategies as st

from toydata.PriorityQueue import HeapPriorityQueue, SortedPriorityQueue, UnsortedPriorityQueue
from toydata.utils import Empty


class TestUnsortedPriorityQueue:
    def test_demo_examples(self) -> None:
        P = UnsortedPriorityQueue()
        assert P.is_empty()
        P.add(5, "A")
        assert not P.is_empty()
        assert repr(P) == "{(5, A)}"
        P.add(9, "C")
        P.add(3, "B")
        P.add(7, "D")
        assert P.min() == (3, "B")
        assert P.remove_min() == (3, "B")
        assert P.remove_min() == (5, "A")
        assert len(P) == 2
        assert P.remove_min() == (7, "D")
        assert P.remove_min() == (9, "C")
        assert P.is_empty()
        pytest.raises(Empty, P.remove_min)


class TestSortedPriorityQueue:
    def test_demo_exmples(self) -> None:
        P = SortedPriorityQueue()
        assert P.is_empty()
        P.add(5, "A")
        assert not P.is_empty()
        assert repr(P) == "{(5, A)}"
        P.add(9, "C")
        P.add(3, "B")
        P.add(7, "D")
        assert P.min() == (3, "B")
        assert P.remove_min() == (3, "B")
        assert P.remove_min() == (5, "A")
        assert len(P) == 2
        assert P.remove_min() == (7, "D")
        assert P.remove_min() == (9, "C")
        assert P.is_empty()
        pytest.raises(Empty, P.remove_min)


class TestHeapPriorityQueue:
    def test_demo_exmples(self) -> None:
        P = HeapPriorityQueue()
        assert P.is_empty()
        P.add(5, "A")
        assert not P.is_empty()
        assert repr(P) == "{(5, A)}"
        P.add(9, "C")
        P.add(3, "B")
        P.add(7, "D")
        assert P.min() == (3, "B")
        assert P.remove_min() == (3, "B")
        assert P.remove_min() == (5, "A")
        assert len(P) == 2
        assert P.remove_min() == (7, "D")
        assert P.remove_min() == (9, "C")
        assert P.is_empty()
        pytest.raises(Empty, P.remove_min)


@pytest.mark.parametrize("factory", [UnsortedPriorityQueue, SortedPriorityQueue, HeapPriorityQueue])
@given(st.lists(st.integers(), max_size=50))
def test_priority_queue_matches_sorted(factory, keys: list[int]) -> None:
    queue = factory()
    for key in keys:
        queue.add(key, str(key))
    assert [queue.remove_min()[0] for _ in keys] == sorted(keys)
    with pytest.raises(Empty):
        queue.min()
    with pytest.raises(Empty):
        queue.remove_min()
