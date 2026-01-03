import pytest
from TravelRoutes import reconstruct_route


def test_simple_chain():
    routes = {"London": "New York", "New York": "Lima", "Lima": "Sao Paulo"}
    assert reconstruct_route(routes) == ["London", "New York", "Lima", "Sao Paulo"]


def test_single_pair():
    assert reconstruct_route({"A": "B"}) == ["A", "B"]


def test_empty_input_raises():
    with pytest.raises(Exception):
        reconstruct_route({})


def test_large_chain():
    n = 5000
    large_routes = {f"City{i}": f"City{i+1}" for i in range(n)}
    res = reconstruct_route(large_routes)
    assert len(res) == n + 1
    assert res[0] == "City0"
    assert res[-1] == f"City{n}"
