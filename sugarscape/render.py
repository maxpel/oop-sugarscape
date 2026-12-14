"""Show the landscape in the terminal: darker yellow means more sugar."""

YELLOWS = [231, 230, 229, 228, 220]   # terminal colours for 0 to 4 sugar
PLAIN = " .:+#"                       # the same levels without colours


def render(sugar, agents=(), colour=True):
    """The grid as text, one line per row; `agents` are (x, y) cells to mark."""
    occupied = set(agents)
    lines = []
    for y, row in enumerate(sugar):
        line = ""
        for x, amount in enumerate(row):
            level = min(amount, len(PLAIN) - 1)
            if (x, y) in occupied:
                mark = "@"
            else:
                mark = " " if colour else PLAIN[level]
            if colour:
                mark = f"\033[48;5;{YELLOWS[level]}m\033[30m{mark}"
            line += mark
        lines.append(line + ("\033[0m" if colour else ""))
    return "\n".join(lines)
