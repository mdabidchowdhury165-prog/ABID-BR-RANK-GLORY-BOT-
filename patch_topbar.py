with open("main.py", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines(True)

for i in range(max(0, 3540), min(len(lines), 3570)):
    if "top_bar" in lines[i]:
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip(" \t"))]
        lines.insert(i, f"{indent}top_bar = locals().get('top_bar', globals().get('top_bar', f\"{{N.CYAN}}ABID VIP{{N.R}}\"))\n")
        with open("main.py", "w", encoding="utf-8") as f:
            f.writelines(lines)
        print(f"Inserted fallback top_bar before line {i + 1}")
        break
