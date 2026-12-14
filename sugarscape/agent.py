"""Agents: sugar eaters with a place, a vision and a metabolism."""


class Agent:
    """A sugar eater on the landscape.

    While it lives, it has more than zero sugar.
    """

    # north, east, south, west: the same for every agent
    DIRECTIONS = ((0, -1), (1, 0), (0, 1), (-1, 0))

    def __init__(self, x, y, vision, metabolism, sugar):
        if vision < 1:
            raise ValueError(f"vision must be at least 1, not {vision}")
        if metabolism < 0:
            raise ValueError(f"metabolism cannot be negative, not {metabolism}")
        if sugar <= 0:
            raise ValueError(f"a new agent needs some sugar, not {sugar}")
        self.x = x                      # its cell: column x ...
        self.y = y                      # ... and row y
        self.vision = vision            # cells it sees in each direction
        self.metabolism = metabolism    # sugar it burns per step
        self._sugar = sugar             # only eat() changes it
        self.alive = True

    def __repr__(self):
        return (f"Agent(x={self.x}, y={self.y}, vision={self.vision}, "
                f"metabolism={self.metabolism}, sugar={self.sugar})")

    @property
    def sugar(self):
        """Its sugar: above zero while it lives, zero once it has died."""
        return self._sugar

    def cells_in_view(self, size):
        """(distance, x, y) of its own cell and of each cell it sees."""
        cells = [(0, self.x, self.y)]
        for distance in range(1, self.vision + 1):
            for dx, dy in self.DIRECTIONS:
                x = (self.x + dx * distance) % size    # % size: wrap around
                y = (self.y + dy * distance) % size
                cells.append((distance, x, y))
        return cells

    def eat(self, harvest):
        """Add the harvest, then burn this step's sugar.

        An agent left with nothing dies.
        """
        if harvest < 0:
            raise ValueError(f"a harvest cannot be negative, not {harvest}")
        self._sugar += harvest - self.metabolism
        if self._sugar <= 0:
            self._sugar = 0
            self.alive = False
