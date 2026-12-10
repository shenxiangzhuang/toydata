# Queues and priorities

`ArrayQueue[T]` uses a circular buffer that grows and shrinks; `LinkedQueue[T]` uses head and tail pointers. Both provide `enqueue`, `dequeue` and `first`. Operations take amortized O(1) for arrays and O(1) for links.

```python
from toydata import ArrayQueue
from toydata.priorityqueue import HeapPriorityQueue

queue = ArrayQueue[int]()
queue.enqueue(1)
queue.enqueue(2)
assert queue.dequeue() == 1

priority = HeapPriorityQueue[int, str]()
priority.add(10, "later")
priority.add(1, "now")
assert priority.remove_min() == (1, "now")
```

Deques support both ends. `ArrayDeque` uses `add_first` / `add_last`; `LinkedDeque` retains `insert_first` / `insert_last`. Both provide `first`, `last`, `delete_first` and `delete_last`, and return the removed value. Empty access or removal raises `toydata.utils.Empty`.

| Priority queue | Add | Minimum | Remove minimum |
| --- | --- | --- | --- |
| Unsorted list | O(1) | O(n) | O(n) |
| Sorted list | O(n) | O(1) | O(1) |
| Binary heap | O(log n) amortized | O(1) | O(log n) amortized |

Priority keys must be mutually comparable. Duplicate priorities are allowed; their relative removal order is unspecified. Values need not be comparable. All priority queue removals return `(key, value)` pairs.
