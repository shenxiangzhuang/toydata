# ToyData

Learn classic data structures through readable Python implementations. The library has no runtime dependencies and requires Python 3.15+.

```sh
pip install toydata
```

```python
from toydata import ArrayStack

stack = ArrayStack[str]()
stack.push("hello")
assert stack.top() == "hello"
assert stack.pop() == "hello"
```

Start with [lists and stacks](structures/lists.md), then explore [queues](structures/queues.md), [maps](structures/maps.md), [trees](structures/trees.md) and [graphs](structures/graphs.md). The [API reference](api.md) documents public operations and signatures.

The implementations follow *Data Structures and Algorithms in Python* by Goodrich, Tamassia and Goldwasser. Complexity claims refer to the implementation in this repository. See the [changelog](CHANGELOG.md) for compatibility changes.
