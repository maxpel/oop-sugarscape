"""Check your work from the unit 3 lab: python -m sugarscape.check

It tries your class Agent in sugarscape/agent.py and, once you have one, your class
Model in sugarscape/model.py. Each check says what works, or what to fix.
"""
import importlib
import sys

NAMES = ("x", "y", "vision", "metabolism", "sugar")


def find(module, name):
    """The class `name` from sugarscape.<module>, or None if there is no such file."""
    try:
        return getattr(importlib.import_module(f"sugarscape.{module}"), name, None)
    except ModuleNotFoundError as error:
        if error.name == f"sugarscape.{module}":
            return None
        raise


def check_agent(Agent):
    """(passed, message) for each check of the class Agent."""
    try:
        ada = Agent(3, 4, vision=2, metabolism=1, sugar=10)
    except TypeError as error:
        yield False, (f"Agent(3, 4, vision=2, metabolism=1, sugar=10) fails: {error}. "
                      "Does __init__ take (self, x, y, vision, metabolism, sugar)?")
        return
    yield True, "Agent(3, 4, vision=2, metabolism=1, sugar=10) makes an agent"

    missing = [name for name in NAMES if not hasattr(ada, name)]
    if missing:
        yield False, (f"the agent has no {', '.join(missing)}. "
                      f"In __init__, write self.{missing[0]} = {missing[0]}")
        return
    stored = tuple(getattr(ada, name) for name in NAMES)
    yield stored == (3, 4, 2, 1, 10), (
        "it stores x, y, vision, metabolism and sugar" if stored == (3, 4, 2, 1, 10)
        else f"x, y, vision, metabolism and sugar are {stored}, not (3, 4, 2, 1, 10)")

    Agent(0, 1, vision=5, metabolism=3, sugar=20)
    own = tuple(getattr(ada, name) for name in NAMES) == stored
    yield own, ("two agents keep their own data" if own else
                "making a second agent changed the first: are your attributes on the "
                "class instead of on self?")

    text, wanted = repr(ada), "Agent(x=3, y=4, vision=2, metabolism=1, sugar=10)"
    if " object at 0x" in text:
        yield False, f"repr(agent) is Python's default, {text}: write __repr__"
    else:
        same = text.replace(" ", "") == wanted.replace(" ", "")
        yield same, (f"repr(agent) is {text}" if same else
                     f"repr(agent) is {text}, but should be {wanted}")

    yield from check_view(Agent)

    if not hasattr(Agent, "eat"):
        yield False, "there is no method eat(self, harvest) yet"
        return
    try:
        eater = Agent(0, 0, vision=1, metabolism=2, sugar=5)
        eater.eat(3)
    except Exception as error:
        yield False, f"eat(3) fails: {type(error).__name__}: {error}"
        return
    yield eater.sugar == 6, (
        "eat(3) with metabolism 2 takes sugar from 5 to 6" if eater.sugar == 6 else
        f"eat(3) with metabolism 2 should take sugar from 5 to 6, not to {eater.sugar}")


def check_view(Agent):
    """(passed, message) for each check of cells_in_view."""
    if not hasattr(Agent, "cells_in_view"):
        yield False, "there is no method cells_in_view(self, size) yet"
        return
    try:
        cells = list(Agent(0, 0, vision=1, metabolism=2, sugar=5).cells_in_view(5))
        wide = list(Agent(3, 3, vision=2, metabolism=2, sugar=5).cells_in_view(7))
    except Exception as error:
        yield False, f"cells_in_view(5) fails: {type(error).__name__}: {error}"
        return
    if not all(isinstance(c, tuple) and len(c) == 3 for c in cells):
        yield False, f"each cell should be (distance, x, y); yours start {cells[:2]}"
        return
    if len(cells) != 5:
        hint = (" Did you include the agent's own cell, (0, x, y)?" if len(cells) == 4
                else " Its own cell, then one in each of the four directions.")
        yield False, f"with vision 1, there should be 5 cells, not {len(cells)}.{hint}"
        return
    expected = {(0, 0, 0), (1, 0, 4), (1, 1, 0), (1, 0, 1), (1, 4, 0)}
    if set(cells) != expected:
        outside = [c for c in cells if not (0 <= c[1] < 5 and 0 <= c[2] < 5)]
        hint = (f" {outside[0]} is off the grid: wrap around with % size." if outside
                else f" Expected, in any order: {sorted(expected)}.")
        yield False, f"Agent at (0, 0) with vision 1 sees {cells}.{hint}"
        return
    yield True, "cells_in_view: its own cell and one per direction, wrapping around"
    distances = sorted(c[0] for c in wide)
    ok = distances == [0, 1, 1, 1, 1, 2, 2, 2, 2]
    yield ok, ("with vision 2, it sees two cells in each direction" if ok else
               f"with vision 2: 9 cells at distances 0, 1, 2; yours: {distances}")


def check_model(Model, Agent):
    """(passed, message) for each check of the class Model."""
    for args, kwargs in [((), dict(size=20, n_agents=30)), ((20, 30), {}), ((), {})]:
        try:
            model = Model(*args, **kwargs)
            break
        except TypeError:
            continue
    else:
        yield False, "Model(size=20, n_agents=30) fails: what does your __init__ take?"
        return
    agents = getattr(model, "agents", None)
    if not isinstance(agents, list) or not agents:
        yield False, "the model needs a list of its agents, model.agents"
        return
    yield all(isinstance(a, Agent) for a in agents), "model.agents holds Agent objects"
    try:
        for _ in range(5):
            model.step()
    except Exception as error:
        yield False, f"model.step() fails: {type(error).__name__}: {error}"
        return
    cells = [(a.x, a.y) for a in model.agents]
    yield len(cells) == len(set(cells)), (
        "after 5 steps, at most one agent per cell" if len(cells) == len(set(cells))
        else "after 5 steps, two agents share a cell")
    size = getattr(model, "size", None)
    if size is not None:
        inside = all(0 <= x < size and 0 <= y < size for x, y in cells)
        yield inside, ("all agents are on the grid" if inside
                       else "an agent has left the grid: wrap around with % size")


def main():
    Agent = find("agent", "Agent")
    if Agent is None:
        print("No class Agent in sugarscape/agent.py yet: that is the unit 3 lab.")
        return 1
    print("Your Agent")
    results = list(check_agent(Agent))
    Model = find("model", "Model")
    if Model is not None:
        print_results(results)
        print("\nYour Model")
        more = list(check_model(Model, Agent))
        print_results(more)
        results += more
    else:
        print_results(results)
    passed = sum(ok for ok, _ in results)
    advice = "" if passed == len(results) else " Fix the first FIX and run this again."
    print(f"\n{passed} of {len(results)} checks pass.{advice}")
    return 0 if passed == len(results) else 1


def print_results(results):
    for ok, message in results:
        print(f"  {'ok ' if ok else 'FIX'}  {message}")


if __name__ == "__main__":
    sys.exit(main())
