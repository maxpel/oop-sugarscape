"""Agents: sugar eaters with a place, a vision and a metabolism."""


class Agent:
    """A sugar eater on the landscape."""

    # north, east, south, west: the same for every agent
    DIRECTIONS = ((0, -1), (1, 0), (0, 1), (-1, 0))

    def __init__(self, x, y, vision, metabolism, sugar):
        self.x = x                      # its cell: column x ...
        self.y = y                      # ... and row y
        self.vision = vision            # cells it sees in each direction
        self.metabolism = metabolism    # sugar it burns per step
        self.sugar = sugar              # sugar it carries

    def __repr__(self):
        return (f"Agent(x={self.x}, y={self.y}, vision={self.vision}, "
                f"metabolism={self.metabolism}, sugar={self.sugar})")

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
        """Add the harvest, then burn this step's sugar."""
        self.sugar += harvest - self.metabolism
