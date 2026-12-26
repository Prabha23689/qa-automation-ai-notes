import re, os

root = r"d:\Project\ABC\qa-automation-ai-notes"
for dirpath, dirnames, filenames in os.walk(root):
    if ".git" in dirpath or "scratch" in dirpath:
        continue
    for fn in sorted(filenames):
        if not fn.endswith(".md"):
            continue
        p = os.path.join(dirpath, fn)
        t = open(p, encoding="utf-8").read()
        # match "# 📅 DAY 123 —" or "## Day 123 —"
        days = [int(x) for x in re.findall(r'^#{2,4}\s*(?:📅\s*)?DAY\s+(\d+)', t, re.M | re.I)]
        ranges = re.findall(r'^#{2,4}\s*(?:📅\s*)?DAYS?\s+([\d–\-]+)', t, re.M | re.I)
        print(f"{p.replace(root + chr(92), ''):50} days={len(days):3} ranges={len(ranges)} bytes={len(t)}")
        if days:
            nums = sorted(set(days))
            missing = [n for n in range(min(nums), max(nums) + 1) if n not in nums]
            if missing:
                print("    MISSING:", missing[:80])
        if ranges:
            print("    RANGES:", ranges)
