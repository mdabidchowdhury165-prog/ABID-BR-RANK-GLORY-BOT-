with open("main.py", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines(True)

target = "print(f\" {N.CYAN}"
for i in range(max(0, 3530), min(len(lines), 3560)):
    if "inner" in lines[i] and "print(" in lines[i]:
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip(" \t"))]
        lines.insert(i, f"{indent}inner = locals().get('inner', globals().get('inner', 60))\n")
        with open("main.py", "w", encoding="utf-8") as f:
            f.writelines(lines)
        print(f"Inserted fallback inner before line {i + 1}")
        break
