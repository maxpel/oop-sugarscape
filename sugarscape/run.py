"""Run Sugarscape in the terminal: python -m sugarscape.run --help"""
import argparse

from .landscape import full, two_hills
from .render import render


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sugarscape in the terminal")
    parser.add_argument("--size", type=int, default=50, help="cells per side")
    parser.add_argument("--plain", action="store_true", help="no colours")
    args = parser.parse_args(argv)
    sugar = full(two_hills(args.size))
    print(render(sugar, colour=not args.plain))
    print("No agents yet: they arrive in the lab of unit 3.")


if __name__ == "__main__":
    main()
