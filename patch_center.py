with open("main.py", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines(True)

helper = """import re as _re, shutil as _shutil
def _center(s):
    s = str(s)
    plain = _re.sub(r"\\033\\[[0-9;]*m", "", s)
    w = _shutil.get_terminal_size((80, 24)).columns
    pad = max(0, (w - len(plain)) // 2)
    return (" " * pad) + s
"""

for i in range(max(0, 3530), min(len(lines), 3560)):
    if "_center(" in lines[i]:
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip(" \t"))]
        indented_helper = "".join((indent + ln + "\n") if ln.strip() else "\n" for ln in helper.splitlines())
        lines.insert(i, indented_helper)
        if "top_bar" in lines[i + len(helper.splitlines())]:
            lines.insert(i + len(helper.splitlines()), f"{indent}top_bar = locals().get('top_bar', globals().get('top_bar', ''))\n")
        with open("main.py", "w", encoding="utf-8") as f:
            f.writelines(lines)
        print(f"Inserted fallback _center before line {i + 1}")
        break
