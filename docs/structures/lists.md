# Lists and stacks

`Singlellist[T]` uses head and tail pointers. `Doublellist[T]` uses two sentinel nodes. Both accept any iterable; `None` is a valid stored value. `PositionalList[T]` exposes stable positions instead of integer indexes.

```python
from toydata import Singlellist, PositionalList

values = Singlellist([1, 2])
values.insert_after(2, 3)
assert list(values) == [1, 2, 3]

positions = PositionalList[str]()
first = positions.add_first("a")
positions.add_after(first, "b")
assert list(positions) == ["a", "b"]
```

| Operation | Singly linked | Doubly linked |
| --- | --- | --- |
| Add at either end | O(1) | O(1) |
| Remove first | O(1) | O(1) |
| Remove last | O(n) | O(1) |
| Search / change all / remove all | O(n) | O(n) |

Singly linked indexing is O(n) and rejects negative or out-of-range indexes with `IndexError`. Missing values raise `ValueError`. For compatibility, singly linked removal returns a `Node`, while doubly linked removal returns its value. Positions from another list or already deleted positions raise `ValueError`.

`ArrayStack[T]` and `LinkedStack[T]` provide `push`, `top`, `pop`, `is_empty` and `len`. Linked stacks operate at the head in O(1); array push/pop are amortized O(1). Empty access raises `toydata.utils.Empty`.
