import pytest
from hypothesis import given
from hypothesis import strategies as st

from toydata.Maps import SortedTableMap
from toydata.SearchTree import AVLTreeMap, RedBlackTreeMap, SplayTreeMap, TreeMap


class TestAVLTreeMap:
    def test_insert(self) -> None:
        t = AVLTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[1] == "a"
        assert t[2] == "b"
        assert t[3] == "c"
        assert str(t) == "(2:b)\n  (1:a)\n  (3:c)\n"

    def test_change(self) -> None:
        t = AVLTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        t[3] = "cc"
        assert t[3] == "cc"

    def test_delete(self) -> None:
        t = AVLTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        del t[3]
        with pytest.raises(KeyError):
            t[3]


class TestSplayTreeMap:
    def test_insert(self) -> None:
        t = SplayTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[1] == "a"
        assert t[2] == "b"
        assert t[3] == "c"

    def test_change(self) -> None:
        t = SplayTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        t[3] = "cc"
        assert t[3] == "cc"

    def test_delete(self) -> None:
        t = SplayTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        del t[2]
        with pytest.raises(KeyError):
            t[2]


class TestRedBlackTreeMap:
    def test_insert(self) -> None:
        t = RedBlackTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[1] == "a"
        assert t[2] == "b"
        assert t[3] == "c"

    def test_change(self) -> None:
        t = RedBlackTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        t[3] = "cc"
        assert t[3] == "cc"

    def test_delete(self) -> None:
        t = RedBlackTreeMap()
        t[1] = "a"
        t[2] = "b"
        t[3] = "c"
        assert t[3] == "c"
        del t[2]
        with pytest.raises(KeyError):
            t[2]


def assert_tree_invariants(tree, expected: dict[int, int]) -> None:
    assert len(tree) == len(expected)
    assert list(tree) == sorted(expected)

    def visit(node, parent, low, high) -> tuple[int, int]:
        if node is None:
            return 0, 1
        assert node._parent is parent
        key = node._element._key
        assert low is None or low < key
        assert high is None or key < high
        assert node._element._value == expected[key]
        left_height, left_black = visit(node._left, node, low, key)
        right_height, right_black = visit(node._right, node, key, high)
        height = 1 + max(left_height, right_height)
        if isinstance(tree, AVLTreeMap):
            assert abs(left_height - right_height) <= 1
            assert node._height == height
        if isinstance(tree, RedBlackTreeMap):
            assert left_black == right_black
            if node._red:
                assert node._left is None or not node._left._red
                assert node._right is None or not node._right._red
            return height, left_black + (not node._red)
        return height, 1

    if isinstance(tree, RedBlackTreeMap) and tree._root is not None:
        assert not tree._root._red
    visit(tree._root, None, None, None)


@pytest.mark.parametrize("factory", [TreeMap, AVLTreeMap, SplayTreeMap, RedBlackTreeMap])
@given(st.lists(st.tuples(st.integers(0, 30), st.booleans()), max_size=100))
def test_mutations_preserve_tree_invariants(factory, operations: list[tuple[int, bool]]) -> None:
    tree = factory()
    expected: dict[int, int] = {}
    for key, delete in operations:
        if delete:
            if key in expected:
                del tree[key]
                del expected[key]
            else:
                with pytest.raises(KeyError):
                    del tree[key]
        else:
            tree[key] = -key
            expected[key] = -key
        assert_tree_invariants(tree, expected)
    for key in list(expected):
        assert tree[key] == expected[key]
        del tree[key]
        del expected[key]
        assert_tree_invariants(tree, expected)


def test_tree_neighbors_and_splay_access() -> None:
    for factory in (TreeMap, AVLTreeMap, SplayTreeMap, RedBlackTreeMap):
        tree = factory()
        assert tree.first() is None
        assert tree.last() is None
        assert tree.find_position(0) is None
        with pytest.raises(KeyError):
            _ = tree[0]
        for key in [4, 2, 6, 1, 3, 5, 7]:
            tree[key] = key
        assert tree.last().key() == 7
        position = tree.last()
        reverse = []
        while position is not None:
            reverse.append(position.key())
            position = tree.before(position)
        assert reverse == list(range(7, 0, -1))
        assert tree[3] == 3
        if isinstance(tree, SplayTreeMap):
            root = tree.root()
            assert root is not None
            assert root.element()._key == 3


@pytest.mark.parametrize("factory", [TreeMap, AVLTreeMap, SplayTreeMap, RedBlackTreeMap, SortedTableMap])
def test_ordered_map_queries(factory) -> None:
    mapping = factory()
    assert mapping.find_min() is None
    assert mapping.find_ge(0) is None
    assert list(mapping.find_range(None, None)) == []
    for key in [4, 2, 6, 1, 3, 5, 7]:
        mapping[key] = str(key)
    assert list(mapping) == list(range(1, 8))
    assert mapping.find_min() == (1, "1")
    assert mapping.find_ge(0) == (1, "1")
    assert mapping.find_ge(8) is None
    assert list(mapping.find_range(2, 5)) == [(i, str(i)) for i in range(2, 5)]
    assert list(mapping.find_range(None, None)) == [(i, str(i)) for i in range(1, 8)]
    assert list(mapping.find_range(8, None)) == []
    with pytest.raises(KeyError):
        _ = mapping[99]
    with pytest.raises(KeyError):
        del mapping[99]


@pytest.mark.parametrize("factory", [AVLTreeMap, RedBlackTreeMap, SplayTreeMap])
def test_shuffled_insert_delete_sequences(factory) -> None:
    from random import Random

    random = Random(2026)
    for _ in range(8):
        keys = list(range(60))
        random.shuffle(keys)
        tree = factory()
        expected: dict[int, int] = {}
        for key in keys:
            tree[key] = key
            expected[key] = key
            assert_tree_invariants(tree, expected)
        random.shuffle(keys)
        for key in keys:
            del tree[key]
            del expected[key]
            assert_tree_invariants(tree, expected)
