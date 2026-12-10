"""Small examples also exercised against an isolated installed wheel."""

from toydata import AVLTreeMap, Graph, LinkedQueue, LinkedStack
from toydata.PriorityQueue import HeapPriorityQueue


def main() -> None:
    stack = LinkedStack[str]()
    stack.push("hello")
    assert stack.pop() == "hello"
    queue = LinkedQueue[int]()
    for value in range(20):
        queue.enqueue(value)
    assert [queue.dequeue() for _ in range(20)] == list(range(20))
    mapping = AVLTreeMap[int, str]()
    for key in [3, 1, 2]:
        mapping[key] = str(key)
    assert list(mapping.items()) == [(1, "1"), (2, "2"), (3, "3")]
    priority = HeapPriorityQueue[int, str]()
    priority.add(2, "later")
    priority.add(1, "now")
    assert priority.remove_min() == (1, "now")
    graph = Graph(directed=True)
    a, b = graph.insert_vertex("a"), graph.insert_vertex("b")
    graph.insert_edge(a, b)
    assert graph.construct_path(a, b, dfs=False) == [a, b]


if __name__ == "__main__":
    main()
