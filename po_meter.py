import sys
raw = sys.stdin.read().splitlines()
ids = sum(1 for l in raw if l.startswith("msgid ") and l != 'msgid ""')
done = sum(1 for l in raw if l.startswith("msgstr ") and l != 'msgstr ""')
pct = int((done / ids) * 100) if ids else 0
bar = "#" * (pct // 5) + "." * (20 - pct // 5)
print(f"po [{bar}] {pct}% ({done}/{ids})")