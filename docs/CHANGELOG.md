# Changelog

## [Unreleased]

## [2.0.0] - 2026-12-10

### Changed

- Consolidate dependency updates, refresh the locked toolchain and upgrade GitHub Actions.
- Remove Codecov uploads and its README badge; retain the local and CI coverage gate.
- Require Python 3.15+; adopt uv/uv_build, Ruff, ty, prek, just and Zensical.
- Move package sources to `src/` and tests to `tests/`; use lowercase module filenames (for example, `toydata.stack` and `toydata.priorityqueue`). Class names and top-level package imports remain unchanged.
- Add typed generic containers and a `py.typed` marker; remove the redundant `toydata.__version__` export. Query the installed version with `importlib.metadata.version("toydata")`.
- Fix linked-list tail updates, doubly linked removal, same-value replacement loops and None handling. Missing values now raise ValueError and invalid indexes raise IndexError instead of assertions.
- Make linked-stack push/pop O(1); remove the unused list inheritance from linked stacks and queues.
- Fix deque return values, empty access and linked-deque length.
- Make hash-map iteration yield keys and missing-key access/deletion raise KeyError. Fix collision handling, tombstone reuse and sorted-map lower bounds.
- Preserve falsey binary-tree roots, accept the correct breadthfirst spelling, reject invalid traversal names and self-attachment; define empty height as -1.
- Fix red-black-tree right-child discovery and empty splay deletion.
- Clean incident edges on graph vertex deletion, support self-loop removal, fix DFS forests and return the transitive-closure graph.
- Add regression/property tests, a 90% coverage gate and isolated wheel/sdist checks.
- Remove the standalone `examples/` directory and its build, type-check and CI references.
- Separate PR documentation builds from deployment and prepare PyPI Trusted Publishing.

## [1.1.0] - 2023-01-05

### Changed
- Use Poetry to manage the package
- Use MkDocs to build documentation


## [1.0.0] - 2020-01-29

### Added

- [x] Stack: ArrayStack, LinkedStack
- [x] Queue: ArrayQueue, ArrayDeque
- [x] Deque: LinkedDeque
- [x] Positional List: PositionalList
- [x] Priority Queues: UnsortedPriorityQueue, SortedPriorityQueue, HeapPriorityQueue
- [x] LinkedLists: Singlellist, Doublellist
- [x] Hash Tables: ChainHashMap, ProbeHashMap, SortedTableMap
- [x] Trees: LinkedBinaryTree
- [x] Search Trees: AVLTreeMap, SplayTreeMap, RedBlackTreeMap
- [x] Graph: Adjacency Map, DFS/BFS, Floyd-Warshall
