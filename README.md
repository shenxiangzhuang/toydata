# ToyData

**Learning data structures with readable Python code.**

ToyData implements linked lists, stacks, queues, priority queues, maps, balanced search trees and graphs from scratch. It has no runtime dependencies and requires **Python 3.15 or newer**.

```sh
pip install toydata
```

```python
from toydata import ArrayStack, AVLTreeMap

stack = ArrayStack[str]()
stack.push("hello")
assert stack.pop() == "hello"

scores = AVLTreeMap[str, int]()
scores["Ada"] = 10
scores["Grace"] = 20
assert list(scores) == ["Ada", "Grace"]
```

| Structures | Implementations |
| --- | --- |
| Lists | `Singlellist`, `Doublellist`, `PositionalList` |
| Stacks | `ArrayStack`, `LinkedStack` |
| Queues and deques | `ArrayQueue`, `LinkedQueue`, `ArrayDeque`, `LinkedDeque` |
| Priority queues | `UnsortedPriorityQueue`, `SortedPriorityQueue`, `HeapPriorityQueue` |
| Maps | `UnsortedTableMap`, `ChainHashMap`, `ProbeHashMap`, `SortedTableMap` |
| Trees | `LinkedBinaryTree`, `TreeMap`, `AVLTreeMap`, `SplayTreeMap`, `RedBlackTreeMap` |
| Graphs | Adjacency maps, DFS, BFS and transitive closure |

[Documentation](https://shenxiangzhuang.github.io/toydata/) · [Contributing](CONTRIBUTING.md) · [Changes](docs/CHANGELOG.md)

## Development

Install [uv](https://docs.astral.sh/uv/) **0.13.12** and [just](https://just.systems/), then run:

```sh
just setup
just hooks
just check
```

`just check` runs Ruff, ty, pytest with a 90% coverage gate, the strict Zensical documentation build, package construction and isolated distribution verification. `just test tests/test_stack.py` runs a focused test file; add `--no-cov` when running only a subset.

## Reference and license

The main reference is *Data Structures and Algorithms in Python* by Michael T. Goodrich, Roberto Tamassia and Michael H. Goldwasser. Implementations prioritize clarity for learning over production performance.

Licensed under the GNU Lesser General Public License v3; see [LICENSE](LICENSE).
