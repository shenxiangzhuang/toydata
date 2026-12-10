import pytest

from toydata.Maps import ChainHashMap, ProbeHashMap, SortedTableMap, UnsortedTableMap


class TestChainHashMap:
    def test_add(self) -> None:
        t = ChainHashMap()
        with pytest.raises(KeyError):
            t["a"]
        t["a"] = 1
        assert t["a"] == 1

    def test_delete(self) -> None:
        t = ChainHashMap()
        t["a"] = 1
        del t["a"]
        with pytest.raises(KeyError):
            _ = t["a"]

    def test_change(self) -> None:
        t = ChainHashMap()
        t["a"] = 1
        t["a"] = 2
        assert t["a"] == 2


class TestProbeHashMap:
    def test_add(self) -> None:
        t = ProbeHashMap()
        with pytest.raises(KeyError):
            t["a"]
        t["a"] = 1
        assert t["a"] == 1

    def test_delete(self) -> None:
        t = ProbeHashMap()
        t["a"] = 1
        del t["a"]
        with pytest.raises(KeyError):
            t["a"]

    def test_change(self) -> None:
        t = ProbeHashMap()
        t["a"] = 1
        t["a"] = 2
        assert t["a"] == 2


class TestSortedTableMap:
    def testSetGet(self) -> None:
        m = SortedTableMap()
        m["a"] = 1
        assert m["a"] == 1
        m["a"] = 2
        assert m["a"] == 2

    def testDel(self) -> None:
        m = SortedTableMap()
        m["a"] = 1
        del m["a"]
        with pytest.raises(KeyError):
            m["a"]
        with pytest.raises(KeyError):
            m["b"]

    def testFind(self) -> None:
        m = SortedTableMap()
        m["a"] = 1
        m["c"] = 3
        m["b"] = 2
        assert m.find_min() == ("a", 1)
        assert m.find_max() == ("c", 3)
        m["e"] = 5
        assert m.find_ge("d") == ("e", 5)
        assert m.find_lt("d") == ("c", 3)
        assert m.find_lt("c") == ("b", 2)
        assert m.find_gt("c") == ("e", 5)
        assert m.find_gt("d") == ("e", 5)
        assert list(m.find_range("a", "e")) == [("a", 1), ("b", 2), ("c", 3)]
        assert list(m.find_range("a", "d")) == [("a", 1), ("b", 2), ("c", 3)]

    def testPrint(self) -> None:
        m = SortedTableMap()
        m["a"] = 1
        m["c"] = 3
        m["b"] = 2


class CollisionKey(int):
    def __hash__(self) -> int:
        return 1


@pytest.mark.parametrize("factory", [UnsortedTableMap, ChainHashMap, ProbeHashMap, SortedTableMap])
def test_map_collisions_iteration_and_tombstones(factory) -> None:
    mapping = factory()
    expected = {CollisionKey(i): i for i in range(40)}
    for key, value in expected.items():
        mapping[key] = value
    assert dict(mapping.items()) == expected
    assert len(mapping) == 40
    for key in list(expected)[::2]:
        del mapping[key]
        del expected[key]
    for i in range(40, 100):
        mapping[CollisionKey(i)] = i
        expected[CollisionKey(i)] = i
    assert dict(mapping.items()) == expected
    assert str(mapping)
    for key in list(expected):
        del mapping[key]
    for operation in (lambda: mapping[99], lambda: mapping.__delitem__(99)):
        with pytest.raises(KeyError):
            operation()
    assert list(mapping) == []


def test_probe_all_tombstones_and_constructor_validation() -> None:
    mapping = ProbeHashMap[int, int](cap=4)
    mapping._scale = 1
    mapping._shift = 0
    for key in range(4):
        mapping[key] = key
        del mapping[key]
    with pytest.raises(KeyError):
        _ = mapping[8]
    mapping[8] = 8
    assert mapping[8] == 8
    for factory in (ProbeHashMap, ChainHashMap):
        with pytest.raises(ValueError):
            factory(cap=1)


def test_sorted_table_boundaries() -> None:
    mapping = SortedTableMap[int, str]()
    assert mapping.find_max() is None
    assert mapping.find_lt(0) is None
    assert mapping.find_gt(0) is None
    for key in [2, 4, 6]:
        mapping[key] = str(key)
    assert mapping.find_max() == (6, "6")
    assert mapping.find_lt(2) is None
    assert mapping.find_lt(5) == (4, "4")
    assert mapping.find_gt(4) == (6, "6")
    assert mapping.find_gt(6) is None
    assert list(reversed(mapping)) == [6, 4, 2]
