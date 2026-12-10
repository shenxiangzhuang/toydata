import pytest

from toydata.graph import Graph


class TestGraph:
    def test_vertex(self) -> None:
        g = Graph()
        u = g.insert_vertex("u")
        v = g.insert_vertex("v")
        w = g.insert_vertex("w")
        z = g.insert_vertex("z")
        assert g.vertex_count() == 4
        assert "".join(str(n) for n in g.vertices()) == "uvwz"
        g.insert_edge(u, v)
        g.insert_edge(v, w)
        g.insert_edge(u, w)
        g.insert_edge(w, z)
        assert g.degree(u) == 2
        assert g.degree(v) == 2
        assert g.degree(w) == 3
        assert g.degree(z) == 1
        g.remove_vertex(u)
        assert g.vertex_count() == 3
        assert "".join(str(n) for n in g.vertices()) == "vwz"

    def test_edges(self) -> None:
        g = Graph()
        u = g.insert_vertex("u")
        v = g.insert_vertex("v")
        w = g.insert_vertex("w")
        g.insert_vertex("z")
        uv = g.insert_edge(u, v)
        g.insert_edge(v, w)
        g.remove_edges(uv)
        assert g.get_edge(u, v) is None
        assert "".join(str(n) for n in g.vertices()) == "uvwz"

    def test_dfs_bfs(self) -> None:
        g = Graph()
        u = g.insert_vertex("u")
        v = g.insert_vertex("v")
        w = g.insert_vertex("w")
        z = g.insert_vertex("z")
        g.insert_edge(u, v)
        g.insert_edge(v, w)
        g.insert_edge(u, w)
        g.insert_edge(w, z)
        assert g.construct_path(u, w) == [u, v, w]
        assert g.construct_path(u, z) == [u, v, w, z]
        assert g.construct_path(u, w, False) == [u, w]
        assert g.construct_path(u, z, False) == [u, w, z]


@pytest.mark.parametrize("directed", [False, True])
def test_removal_cleans_all_adjacency_maps(directed: bool) -> None:
    graph = Graph(directed)
    a, b, c = [graph.insert_vertex(label) for label in "abc"]
    ab = graph.insert_edge(a, b)
    graph.insert_edge(b, c)
    graph.insert_edge(c, b)
    graph.insert_edge(b, b)
    graph.remove_vertex(b)
    assert graph.edge_count() == 0
    assert graph.edges() == set()
    assert graph.degree(a) == graph.degree(c) == 0
    assert graph.degree(a, outgoing=False) == graph.degree(c, outgoing=False) == 0
    assert graph.bfs(a) == {a: None}
    with pytest.raises(KeyError):
        graph.remove_vertex(b)
    with pytest.raises(KeyError):
        graph.insert_edge(a, b)
    with pytest.raises(ValueError):
        ab.opposite(c)


def test_self_loop_and_stale_edge() -> None:
    graph = Graph()
    a = graph.insert_vertex("a")
    edge = graph.insert_edge(a, a, 1)
    assert graph.edge_count() == 1
    assert edge.endpoint() == (a, a)
    assert edge.element() == 1
    assert edge.opposite(a) is a
    assert str(edge) == "a-(1)-a"
    assert repr(edge) == str(edge)
    assert a.element() == "a"
    assert repr(a) == "a"
    replacement = graph.insert_edge(a, a, 2)
    with pytest.raises(ValueError):
        graph.remove_edges(edge)
    graph.remove_edges(replacement)
    assert graph.edge_count() == 0


@pytest.mark.parametrize("directed", [False, True])
def test_traversal_forest_and_transitive_closure(directed: bool) -> None:
    graph = Graph(directed)
    a, b, c, isolated = [graph.insert_vertex(label) for label in "abcd"]
    graph.insert_edge(a, b)
    graph.insert_edge(b, c)
    forest = graph.dfs_complete()
    assert set(forest) == {a, b, c, isolated}
    assert forest[a] is forest[isolated] is None
    assert forest[b] is not None
    assert forest[c] is not None
    assert graph.construct_path(a, isolated) == []
    closure = graph.floyd_warshall()
    vertices = {v.element(): v for v in closure.vertices()}
    assert closure.get_edge(vertices["a"], vertices["c"]) is not None
    assert graph.get_edge(a, c) is None
    assert closure.is_directed() == directed
    if directed:
        assert closure.get_edge(vertices["c"], vertices["a"]) is None
