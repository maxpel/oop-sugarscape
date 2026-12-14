import pytest

from sugarscape.agent import Agent


def make_agent(**changes):
    values = dict(x=0, y=0, vision=1, metabolism=2, sugar=5)
    values.update(changes)
    return Agent(**values)


def test_eating_adds_the_harvest_and_burns_the_metabolism():
    agent = make_agent()
    agent.eat(3)
    assert agent.sugar == 6
    assert agent.alive


def test_an_agent_left_with_nothing_dies():
    agent = make_agent(metabolism=4, sugar=1)
    agent.eat(0)
    assert not agent.alive
    assert agent.sugar == 0


def test_sugar_cannot_be_set_from_outside():
    agent = make_agent()
    with pytest.raises(AttributeError):
        agent.sugar = 100


@pytest.mark.parametrize("bad", [dict(vision=0), dict(metabolism=-1), dict(sugar=0)])
def test_impossible_agents_are_refused(bad):
    with pytest.raises(ValueError):
        make_agent(**bad)


def test_the_view_wraps_around_the_edges():
    agent = make_agent(vision=1)
    cells = {(x, y) for d, x, y in agent.cells_in_view(5)}
    assert cells == {(0, 0), (0, 4), (1, 0), (0, 1), (4, 0)}
