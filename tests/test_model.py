import pytest

from sugarscape.model import Model


def test_same_seed_same_run():
    a, b = Model(size=20, n_agents=60, seed=1), Model(size=20, n_agents=60, seed=1)
    for _ in range(20):
        a.step()
        b.step()
    state = lambda model: [(x.x, x.y, x.sugar) for x in model.agents]
    assert state(a) == state(b)


def test_too_many_agents_are_refused():
    with pytest.raises(ValueError):
        Model(size=3, n_agents=10)


def test_an_agent_moves_to_the_most_sugar_in_view():
    model = Model(size=7, n_agents=1, seed=0)
    agent = model.agents[0]
    model.occupant[agent.y][agent.x] = None       # move it to (3, 3), in both places
    agent.x, agent.y, agent.vision = 3, 3, 2
    model.occupant[3][3] = agent
    for row in model.sugar:
        row[:] = [0] * 7
    model.sugar[3][5] = 2                          # two cells east
    model.sugar[1][3] = 1                          # two cells north
    model.move(agent)
    assert (agent.x, agent.y) == (5, 3)


@pytest.mark.parametrize("seed", range(5))
def test_the_rules_hold_after_every_step(seed):
    model = Model(size=20, n_agents=80, seed=seed)
    for _ in range(30):
        model.step()
        cells = [(agent.x, agent.y) for agent in model.agents]
        assert len(cells) == len(set(cells))   # one agent per cell at most
        for agent in model.agents:
            assert agent.alive and agent.sugar > 0             # only the living remain
            assert model.occupant[agent.y][agent.x] is agent   # both agree
        for y in range(model.size):
            for x in range(model.size):
                assert 0 <= model.sugar[y][x] <= model.capacity[y][x]
