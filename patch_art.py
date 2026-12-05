with open("main.py", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines(True)

for i in range(max(0, 3545), min(len(lines), 3570)):
    if "for row in art:" in lines[i]:
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip(" \t"))]
        lines.insert(i, f"{indent}art = locals().get('art', globals().get('art', globals().get('Art', [])))\n")
        with open("main.py", "w", encoding="utf-8") as f:
            f.writelines(lines)
        print(f"Inserted fallback art before line {i + 1}")
        break
