"""Cosmic Breath: order only. No durations. A model supplies the numbers."""
LETTERS = "zyxwvutsrqponmlkjihgfedcb"

def levels():
    h = lambda c: f"2↑↑{ord(c) - ord('a') + 1}"
    out = [(f"sub-{c}tom", h(c)) for c in LETTERS]
    out.append(("atom", "2↑↑1"))
    out += [(f"{c}tom", h(c)) for c in reversed(LETTERS)]
    return out

def checkpoints(z_first=1089.0):
    """A CHOICE, not part of the algorithm: 51 equal steps in ln(1+z),
    from the CMB (sub-ztom) to today (ztom)."""
    return [(1 + z_first) ** ((50 - i) / 50) - 1 for i in range(51)]
