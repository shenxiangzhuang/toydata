# Maps and search trees

Maps support `mapping[key]`, assignment, deletion, `len`, `items` and iteration over **keys**. Missing keys raise `KeyError`; assigning an existing key replaces its value.

```python
from toydata import AVLTreeMap

mapping = AVLTreeMap[int, str]()
for key in [3, 1, 2]:
    mapping[key] = str(key)
assert list(mapping) == [1, 2, 3]
assert list(mapping.find_range(1, 3)) == [(1, "1"), (2, "2")]
```

| Implementation | Lookup | Insert / delete |
| --- | --- | --- |
| UnsortedTableMap | O(n) | O(n) |
| ChainHashMap / ProbeHashMap | Expected O(1), worst O(n) | Expected amortized O(1), worst O(n) |
| SortedTableMap | O(log n) | O(n) |
| TreeMap | O(h) | O(h) |
| AVLTreeMap / RedBlackTreeMap | O(log n) | O(log n) |
| SplayTreeMap | Amortized O(log n) | Amortized O(log n) |

`h` is tree height, up to n in an unbalanced tree. Hash maps require hashable keys; ordered maps require mutually comparable keys. Ordered range queries are half-open (`start <= key < stop`); `None` means an unbounded endpoint. `find_min` and `find_ge` return a pair or `None`. Sorted tables also expose `find_max`, `find_lt`, `find_gt` and reversed key iteration.

AVL trees maintain subtree heights; red-black trees maintain color and black-height constraints. Splay trees move accessed nodes toward the root, including on lookups. Traversal of tree maps is O(n); range traversal is O(h + number of results).
