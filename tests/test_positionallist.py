import pytest

from toydata.positionallist import PositionalList


class TestPositionalList:
    def test_demo_exmples(self) -> None:
        L = PositionalList()
        assert L.is_empty()
        assert L.first() is None
        L.add_last(8)
        assert not L.is_empty()
        p = L.first()
        assert p is not None
        assert p._node._element == 8
        q = L.add_after(p, 5)
        assert L.before(q) == p
        r = L.add_before(q, 3)
        assert r.element() == 3
        assert L.after(p) == r
        assert L.before(p) is None
        L.add_first(9)
        last = L.last()
        assert last is not None
        assert L.delete(last) == 5
        assert L.replace(p, 7) == 8


def test_positional_list_invalid_positions() -> None:
    first, second = PositionalList[int](), PositionalList[int]()
    position = first.add_first(1)
    assert position != object()
    with pytest.raises(ValueError, match="container"):
        second.delete(position)
    assert first.delete(position) == 1
    with pytest.raises(ValueError, match="valid"):
        first.delete(position)
    with pytest.raises(TypeError):
        first._validate(None)
