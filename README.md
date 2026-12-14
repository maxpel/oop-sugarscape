# oop-sugarscape

Sugarscape, the artificial society of Epstein and Axtell (1996), built step by step for the
course *Object-Oriented Programming* at Central European University. Python 3.11 or newer,
standard library only (plus `pytest` for the tests, from branch `u03`).

## Run it

```bash
python -m sugarscape.run                 # in a terminal at least 50 lines high
python -m sugarscape.run --plain --size 30   # without colours, and smaller
python -m sugarscape.check                   # checks your Agent and Model (unit 3 lab)
```

## The model

Simplified from chapter 2 of Epstein and Axtell (1996), following the specification of
Izquierdo et al. (2009):

- **Landscape:** 50 by 50 cells that wrap around at the edges. Each cell holds up to 4 sugar,
  its capacity, and the capacities form two hills. Every step, each cell regrows 1 sugar, up
  to its capacity (rule G).
- **Agents:** 250 at the start, at most one per cell. Each has a vision of 1 to 6 cells, a
  metabolism of 1 to 4 sugar per step, and starts with 5 to 25 sugar.
- **Rule M:** every step, in a new random order, each agent looks as far as its vision in the
  four directions north, east, south and west. Of its own cell and the free cells it sees, it
  moves to the one with the most sugar (the nearest on ties, then at random), harvests all of
  it, and burns its metabolism. An agent left with zero sugar or less dies.

## Where we are

Each branch holds what two units build, and grows out of the one before.

| Tag or branch | After unit | What it holds |
|---|---|---|
| `start` | | the landscape with two sugar hills and the terminal renderer; no agents |
| `u03` | 3 and 4 | agents that move, harvest and keep their rules, with tests |
| `u05` | 5 and 6 | a landscape that owns positions; rules as classes |
| `u07` | 7 and 8 | games of cooperation, strategies, opinions on a grid or a network |
| `u09` | 9 and 10 | disease, a configuration, data collected over time |

Each unit's result also has a tag of its own, which never moves:

```bash
git switch u03          # the branch after units 3 and 4, with any later fixes
git checkout unit3      # exactly as it was after unit 3
git diff unit3 unit4    # what unit 4 changed
```

## Design decisions

Every design decision has a short entry in [DECISIONS.md](DECISIONS.md): what we had to
decide, the options, what we chose and what follows from it. Keep one like it for your project.

## References

Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the
Bottom Up*. Brookings Institution Press and MIT Press.

Izquierdo, L. R., Izquierdo, S. S., Galán, J. M., & Santos, J. I. (2009). Techniques to
understand computer simulations: Markov chain analysis. *Journal of Artificial Societies and
Social Simulation*, 12(1), 6, appendix B.

## Licence

MIT, see [LICENSE](LICENSE).
