"""Run Sugarscape in the terminal: python -m sugarscape.run --help"""
import argparse
import time

from .model import Model
from .render import render

CLEAR = "\033[H\033[2J"   # move the cursor to the top and clear the screen


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sugarscape in the terminal")
    parser.add_argument("--size", type=int, default=50, help="cells per side")
    parser.add_argument("--agents", type=int, default=250, help="agents at the start")
    parser.add_argument("--steps", type=int, default=50, help="steps to run")
    parser.add_argument("--seed", type=int, default=None, help="same seed, same run")
    parser.add_argument("--delay", type=float, default=0.1, help="pause between steps")
    parser.add_argument("--plain", action="store_true", help="no colours")
    args = parser.parse_args(argv)
    model = Model(args.size, args.agents, seed=args.seed)
    for _ in range(args.steps):
        model.step()
        positions = [(agent.x, agent.y) for agent in model.agents]
        poorest = min((agent.sugar for agent in model.agents), default=0)
        screen = render(model.sugar, positions, colour=not args.plain)
        print(screen if args.plain else CLEAR + screen)
        print(f"step {model.time}: {len(model.agents)} agents, "
              f"the poorest has {poorest} sugar")
        time.sleep(args.delay)


if __name__ == "__main__":
    main()
