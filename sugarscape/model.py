"""The model: the landscape, the agents, and what happens in one step."""
import random

from .agent import Agent
from .landscape import full, grow_back, two_hills


class Model:
    """Sugarscape: agents move to the best cell they see, and eat its sugar."""

    def __init__(self, size=50, n_agents=250, seed=None):
        if size < 1:
            raise ValueError(f"size must be at least 1, not {size}")
        if not 0 <= n_agents <= size * size:
            raise ValueError(f"{n_agents} agents do not fit on {size * size} cells")
        # the model's only source of chance: same seed, same run
        self.rng = random.Random(seed)
        self.size = size
        self.capacity = two_hills(size)
        self.sugar = full(self.capacity)
        # occupant[y][x]: the agent on that cell, or None
        self.occupant = [[None] * size for _ in range(size)]
        self.agents = []
        cells = [(x, y) for y in range(size) for x in range(size)]
        for x, y in self.rng.sample(cells, n_agents):
            agent = Agent(x, y, vision=self.rng.randint(1, 6),
                          metabolism=self.rng.randint(1, 4),
                          sugar=self.rng.randint(5, 25))
            self.agents.append(agent)
            self.occupant[y][x] = agent
        self.time = 0

    def step(self):
        """One step: rule G, then rule M for each agent, in a new order."""
        grow_back(self.sugar, self.capacity)
        self.rng.shuffle(self.agents)
        for agent in self.agents:
            self.move(agent)
            agent.eat(self.harvest(agent.x, agent.y))
        self.remove_dead()
        self.time += 1

    def move(self, agent):
        """Rule M: go to the free cell in view with the most sugar.

        Its own cell counts too. Ties go to the nearest, then at random.
        """
        free = [(d, x, y) for d, x, y in agent.cells_in_view(self.size)
                if self.occupant[y][x] is None or self.occupant[y][x] is agent]
        most = max(self.sugar[y][x] for d, x, y in free)
        nearest = min(d for d, x, y in free if self.sugar[y][x] == most)
        x, y = self.rng.choice([(x, y) for d, x, y in free
                                if self.sugar[y][x] == most and d == nearest])
        self.occupant[agent.y][agent.x] = None
        agent.x, agent.y = x, y
        self.occupant[y][x] = agent

    def harvest(self, x, y):
        """Take all the sugar in a cell."""
        amount = self.sugar[y][x]
        self.sugar[y][x] = 0
        return amount

    def remove_dead(self):
        """Take the dead off the grid and out of the list, after the loop."""
        for agent in self.agents:
            if not agent.alive:
                self.occupant[agent.y][agent.x] = None
        self.agents = [agent for agent in self.agents if agent.alive]
