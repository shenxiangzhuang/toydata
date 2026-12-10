# Binary trees

`LinkedBinaryTree[T]` stores elements at positions with parent, left and right links. Its underscored mutators are available for teaching and for search-tree subclasses.

```python
from toydata import LinkedBinaryTree

tree = LinkedBinaryTree(0)
root = tree.root()
tree._add_left(root, 1)
tree._add_right(root, 2)
assert [p.element() for p in tree.inorder()] == [1, 0, 2]
assert tree.height() == 1
```

Traversals are `preorder`, `postorder`, `inorder` and `breadthfirst`, each O(n). `positions(name)` selects a traversal; unknown names raise `ValueError`. The old spelling `breathfirst` remains accepted. Height is O(n), depth is O(h), and an empty tree has height -1.

A constructor argument of `None` creates an empty tree; other falsey values such as 0 are valid roots. Use `_add_root(None)` to explicitly store a None root. Deleted positions and positions from a different tree are rejected. `_attach` consumes two distinct donor trees and requires a leaf destination.
