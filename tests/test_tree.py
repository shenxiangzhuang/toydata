import pytest

from toydata.tree import LinkedBinaryTree


class TestTree:
    def test_init(self) -> None:
        t1 = LinkedBinaryTree()
        assert t1._root is None
        assert len(t1) == 0
        t1._add_root(1)
        position = t1.root()
        assert position is not None
        assert position.element() == 1
        assert len(t1) == 1
        t2 = LinkedBinaryTree(2)
        position = t2.root()
        assert position is not None
        assert position.element() == 2
        assert len(t2) == 1

    def test_add(self) -> None:
        t = LinkedBinaryTree(1)
        t._add_left(t.root(), 2)
        t._add_right(t.root(), 3)
        position = t.root()
        assert position is not None
        assert position.element() == 1
        position = t.left(t.root())
        assert position is not None
        assert position.element() == 2
        position = t.right(t.root())
        assert position is not None
        assert position.element() == 3
        assert len(t) == 3
        t21 = t._add_left(t.left(t.root()), 21)
        t22 = t._add_right(t.left(t.root()), 22)
        t31 = t._add_left(t.right(t.root()), 31)
        t32 = t._add_right(t.right(t.root()), 32)
        assert t21.element() == 21
        assert t22.element() == 22
        assert t31.element() == 31
        assert t32.element() == 32
        assert len(t) == 7

    def test_replace(self) -> None:
        t = LinkedBinaryTree(1)
        t._replace(t.root(), 2)
        position = t.root()
        assert position is not None
        assert position.element() == 2
        tl = t._add_left(t.root(), 3)
        assert tl.element() == 3
        t._replace(t.left(t.root()), 4)
        assert tl.element() == 4

    def test_delete(self) -> None:
        t = LinkedBinaryTree(1)
        t._delete(t.root())
        assert t._root is None
        t._add_root(1)
        t._add_left(t.root(), 2)
        assert len(t) == 2
        t._delete(t.root())
        position = t.root()
        assert position is not None
        assert position.element() == 2
        assert len(t) == 1

    def test_print(self) -> None:
        t = LinkedBinaryTree(1)
        t._add_left(t.root(), 2)
        t._add_right(t.root(), 3)
        t._add_left(t.left(t.root()), 21)
        t._add_right(t.left(t.root()), 22)
        t._add_left(t.right(t.root()), 31)
        t._add_right(t.right(t.root()), 32)
        s = "1\n  2\n    21\n    22\n  3\n    31\n    32\n"
        assert str(t) == s


def test_falsy_root_and_traversals() -> None:
    tree = LinkedBinaryTree(0)
    root = tree.root()
    assert root is not None
    left = tree._add_left(root, 1)
    tree._add_right(root, 2)
    tree._add_left(left, 3)
    assert tree.height() == 2
    assert tree.depth(left) == 1
    for method, expected in [
        ("preorder", [0, 1, 3, 2]),
        ("postorder", [3, 1, 2, 0]),
        ("inorder", [3, 1, 0, 2]),
        ("breadthfirst", [0, 1, 2, 3]),
        ("breathfirst", [0, 1, 2, 3]),
    ]:
        assert [p.element() for p in tree.positions(method)] == expected
    assert list(tree) == [0, 1, 3, 2]
    assert str(root) == "0"
    assert root != object()
    assert tree.sibling(root) is None
    with pytest.raises(ValueError):
        tree.positions("unknown")
    with pytest.raises(ValueError):
        tree._add_root(0)
    with pytest.raises(ValueError):
        tree._add_left(root, 0)
    with pytest.raises(ValueError):
        tree._add_right(root, 0)
    with pytest.raises(ValueError):
        tree._delete(root)
    empty = LinkedBinaryTree[int]()
    assert empty.height() == -1
    assert str(empty) == "Empty"
    for method in (empty.preorder, empty.postorder, empty.inorder, empty.breadthfirst):
        assert list(method()) == []


def test_attach_and_position_validation() -> None:
    tree = LinkedBinaryTree(0)
    root = tree.root()
    left, right = LinkedBinaryTree(1), LinkedBinaryTree(2)
    with pytest.raises(ValueError):
        tree._attach(root, tree, right)
    with pytest.raises(ValueError):
        tree._attach(root, left, left)
    with pytest.raises(ValueError):
        tree._delete(left.root())
    with pytest.raises(TypeError):
        tree._validate(None)
    tree._attach(root, left, right)
    assert len(tree) == 3
    assert len(left) == len(right) == 0
    with pytest.raises(ValueError):
        tree._attach(root, left, right)
    position = tree.left(root)
    assert tree._delete(position) == 1
    with pytest.raises(ValueError):
        tree._delete(position)
    assert tree._delete(tree.right(root)) == 2
    tree._attach(root, left, right)
    assert len(tree) == 1
