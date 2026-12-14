# Design decisions

One entry per decision: what we had to decide, the options, what we chose, and what follows.
The unit in brackets is where the decision was made.

## 1. The landscape is a list of lists (start)

- **Decide:** how to store a 50 by 50 grid of sugar.
- **Options:** a list of lists; a dict from `(x, y)` to sugar; a NumPy array.
- **Choice:** a list of rows, `grid[y][x]`. It needs nothing beyond Python, and you know lists.
- **Follows:** every row must be a list of its own, or several rows become one (unit 2), so
  `full()` copies row by row. Unit 12 times this grid against NumPy.

## 2. The grid wraps around (start)

- **Decide:** what happens at the edges.
- **Options:** walls; wrapping around, like a torus.
- **Choice:** wrapping, as in Epstein and Axtell. Coordinates are taken modulo the size.
- **Follows:** every cell has four neighbours, and no code needs a special case for the edge.

## 3. Two hills from a formula (start)

- **Decide:** where the sugar is.
- **Options:** the book's map, read from a file of numbers; a formula.
- **Choice:** a formula with two summits, capacity 0 to 4. The shape is close to the book's,
  and it works for any size, which keeps tests small and fast.
- **Follows:** our numbers will not match the book's exactly, only its patterns.

## 4. Output in the terminal (start)

- **Decide:** how to show the model.
- **Options:** a plotting library; a window; plain text.
- **Choice:** text with colour codes, and `--plain` for terminals without colours.
- **Follows:** no dependencies to install. The model itself never prints: only `run.py` does.

## 5. An agent can stay where it is (unit 3)

- **Decide:** which cells an agent may move to.
- **Options:** only the cells it sees; those plus its own cell.
- **Choice:** its own cell counts too, at distance 0, and so do cells it sees that are free.
  Ties go to the nearest cell, then are broken at random. This follows the specification of
  rule M in Izquierdo et al. (2009), appendix B, which summarises the book.
- **Follows:** an agent on the best cell in view stays and eats what grew back.

## 6. The model moves the agents (unit 3)

- **Decide:** who carries out rule M, the agent or the model?
- **Options:** `agent.move(model)`; `model.move(agent)`.
- **Choice:** the model, because it holds the grid and knows which cells are taken.
- **Follows:** the agent stores its position, and so does the grid (`occupant`). Two copies
  of one fact must always agree. Unit 5 comes back to this.

## 7. Only eat() changes an agent's sugar (unit 4)

- **Decide:** how to keep a living agent's sugar above zero.
- **Options:** trust every caller; check after each step; let the agent guard its own sugar.
- **Choice:** `sugar` is a read-only property, and `eat()` is the only way to change it. An
  agent left with zero or less sugar dies, as in the specification of rule M.
- **Follows:** `agent.sugar = 100` raises an error, and the tests check the rule after every step.

## 8. One random generator, owned by the model (unit 4)

- **Decide:** where chance comes from.
- **Options:** the `random` module everywhere; one `random.Random(seed)` per model.
- **Choice:** one generator per model, used for placing agents, their order and ties.
- **Follows:** the same seed gives the same run, so a run can be repeated and tested.

## 9. The dead leave after the loop (unit 4)

- **Decide:** when a dead agent is removed.
- **Options:** at once, inside the loop over the agents; after the loop.
- **Choice:** after the loop. Removing items from a list while looping over it skips some.
- **Follows:** a dead agent keeps its cell until the end of the step.
