import pytest

from toydata.linkedlists import Doublellist, Singlellist
from toydata.utils import Empty


class TestSinglellist:
    def test_init_items(self) -> None:
        sll = Singlellist([1, 2, 3])
        assert len(sll) == 3
        assert sll.head is not None
        assert sll.head.value == 1
        assert sll.tail is not None
        assert sll.tail.value == 3
        assert str(sll) == "SLL[1, 2, 3]"

    def test_contains(self) -> None:
        sll = Singlellist()
        assert 1 not in sll
        sll = Singlellist([1, 2, 3])
        assert 1 in sll
        assert 0 not in sll
        assert "0" not in sll

    def test_empty(self) -> None:
        sll = Singlellist()
        assert sll.is_empty()
        sll.add_first(1)
        assert not sll.is_empty()

    def test_add_first(self) -> None:
        sll = Singlellist()
        assert sll.head is None
        sll.add_first(1)
        assert sll.head is not None
        assert sll.head.value == 1
        sll.add_first(2)
        assert sll.head is not None
        assert sll.head.value == 2

    def test_add_last(self) -> None:
        sll = Singlellist()
        assert sll.tail is None
        sll.add_last(1)
        assert sll.tail is not None
        assert sll.tail.value == 1
        sll.add_last(2)
        assert sll.tail is not None
        assert sll.tail.value == 2

    def test_insert_after(self) -> None:
        sll = Singlellist([1, 2, 3])
        sll.insert_after(1, 11)
        assert sll[1] == 11
        sll.insert_after(3, 33)
        assert sll[4] == 33

    def test_remove_first(self) -> None:
        sll = Singlellist([1, 2, 3])
        sll.remove_first()
        assert sll[0] == 2
        sll.remove_first()
        assert sll[0] == 3
        sll.remove_first()
        assert sll.is_empty()

    def test_remove_last(self) -> None:
        sll = Singlellist([1, 2, 3])
        sll.remove_last()
        assert sll[1] == 2

    def test_remove(self) -> None:
        sll = Singlellist([1, 2, 3])
        sll.remove(1)
        assert sll.head is not None
        assert sll.head.value == 2
        sll.remove(3)
        assert sll.tail is not None
        assert sll.tail.value == 2

    def test_remove_all(self) -> None:
        sll = Singlellist([1, 1, 2, 3, 3])
        sll.remove_all(1)
        assert str(sll) == "SLL[2, 3, 3]"
        sll.remove_all(3)
        assert str(sll) == "SLL[2]"
        sll.remove_all(2)
        assert sll.is_empty()

    def test_change(self) -> None:
        sll = Singlellist([1, 2, 3])
        sll.change(1, 0)
        assert sll.head is not None
        assert sll.head.value == 0
        sll.change(3, 4)
        assert sll.tail is not None
        assert sll.tail.value == 4

    def test_change_all(self) -> None:
        sll = Singlellist([1, 1, 2, 3, 3])
        sll.change_all(1, 0)
        assert str(sll) == "SLL[0, 0, 2, 3, 3]"
        sll.change_all(3, 4)
        assert str(sll) == "SLL[0, 0, 2, 4, 4]"

    def test_search(self) -> None:
        sll = Singlellist([1, 2, 3])
        assert 1 in sll
        assert 0 not in sll


class TestDoblellist:
    def test_init(self) -> None:
        dll = Doublellist()
        assert str(dll) == "Header->Tailer"
        assert len(dll) == 0
        assert dll.is_empty()

    def test_addfirst(self) -> None:
        dll = Doublellist()
        dll.add_first(1)
        assert dll.first() == 1

    def test_addlast(self) -> None:
        dll = Doublellist()
        dll.add_last(1)
        assert dll.last() == 1

    def test_insert_after(self) -> None:
        dll = Doublellist()
        dll.add_first(1)
        dll.insert_after(1, 2)
        assert dll.last() == 2

    def test_remove_first(self) -> None:
        dll = Doublellist()
        dll.add_first(1)
        dll.add_last(2)
        dll.remove_first()
        assert dll.first() == 2

    def test_remove_last(self) -> None:
        dll = Doublellist()
        dll.add_first(1)
        dll.add_last(2)
        dll.remove_last()
        assert dll.first() == 1

    def test_remove(self) -> None:
        dll = Doublellist()
        dll.add_last(1)
        dll.add_last(2)
        dll.add_last(1)
        dll.remove(1)
        assert dll.first() == 2
        assert dll.last() == 1

    def test_remove_all(self) -> None:
        dll = Doublellist()
        dll.add_last(1)
        dll.add_last(2)
        dll.add_last(1)
        dll.remove_all(1)
        assert dll.last() == 2
        assert len(dll) == 1

    def test_change(self) -> None:
        dll = Doublellist()
        dll.add_last(1)
        dll.add_last(2)
        dll.add_last(1)
        dll.change(1, 0)
        assert dll.first() == 0
        assert dll.last() == 1

    def test_change_all(self) -> None:
        dll = Doublellist()
        dll.add_last(1)
        dll.add_last(2)
        dll.add_last(1)
        dll.change_all(1, 0)
        assert dll.first() == 0
        assert dll.last() == 0

    def test_search(self) -> None:
        dll = Doublellist()
        assert 1 not in dll
        dll.add_first(1)
        assert 1 in dll


@pytest.mark.parametrize("factory", [Singlellist, Doublellist])
def test_linked_list_none_replacement_and_reuse(factory) -> None:
    linked = factory([None, 1, 1])
    linked.change_all(1, 1)  # Must terminate when old and new values match.
    linked.insert_after(None, 2)
    assert list(linked) == [None, 2, 1, 1]
    assert "None" in str(linked)
    linked.remove_all(1)
    linked.remove_all(None)
    assert list(linked) == [2]
    linked.remove_first()
    assert len(linked) == 0
    linked.add_last(4)
    linked.insert_after(4, 5)
    linked.add_last(6)
    assert list(linked) == [4, 5, 6]
    result = linked.remove_last()
    assert (result.value if isinstance(linked, Singlellist) else result) == 6
    assert list(linked) == [4, 5]
    for method in (linked.remove, lambda value: linked.change(value, 1), lambda value: linked.insert_after(value, 1)):
        with pytest.raises(ValueError):
            method(99)
    linked.remove_all(4)
    linked.remove_all(5)
    for method in (linked.remove_first, linked.remove_last):
        with pytest.raises(Empty):
            method()


def test_single_list_indices_and_nodes() -> None:
    linked = Singlellist([1])
    assert str(linked.head) == "Node(1)"
    with pytest.raises(IndexError):
        _ = linked[-1]
    with pytest.raises(IndexError):
        linked[1] = 2
    linked.remove_last()
    assert linked.head is linked.tail is None
    linked.add_first(2)
    linked.remove(2)
    assert linked.head is linked.tail is None
