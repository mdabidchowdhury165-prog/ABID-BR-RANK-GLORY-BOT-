with open("main.py", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines(True)

fallback = """class _N:
    B = "\\033[1m"
    R = "\\033[0m"
    CYAN = "\\033[96m"
    ICE = "\\033[38;5;159m"
    TEAL = "\\033[36m"
    EMERALD = "\\033[38;5;48m"
    GOLD = "\\033[38;5;220m"
    AMBER = "\\033[38;5;214m"
    SLATE = "\\033[38;5;245m"
    MINT = "\\033[38;5;121m"
N = _N
"""

if len(lines) >= 3524 and "class _N:" not in "".join(lines[3515:3530]):
    lines.insert(3523, fallback)
    with open("main.py", "w", encoding="utf-8") as f:
        f.writelines(lines)
    print("Inserted fallback N")
