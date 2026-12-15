import re
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
  def __init__(self):
      super().__init__()
      self.tokens = []
  def handle_data(self, data):
      t = data.strip()
      if t:
          self.tokens.append(t)

p = TextExtractor()
p.feed(open("build/artifacts/gcov/gcovr/GcovCoverageResults.html").read())
txt = " ".join(p.tokens)

# Extract overall totals
m = re.search(r"Lines:\s*(\d+\s*/\s*\d+\s*[\d.]+%).*?Branches:\s*(\d+\s*/\s*\d+\s*[\d.]+%).*?Conditions:\s*(\d+\s*/\s*\d+\s*[\d.]+%).*?Functions:\s*(\d+\s*/\s*\d+\s*[\d.]+%)", txt)
if m:
  print(f"**Total** — **Lines:** {m.group(1)} | **Branches:** {m.group(2)} | **Conditions (MC/DC):** {m.group(3)} | **Functions:** {m.group(4)}\n")

# Extract per-file rows
print("| File | Lines | Branches | Conditions | Functions |")
print("| :--- | :---: | :---: | :---: | :---: |")
pattern = re.compile(r"([\w.-]+\.[ch])\s+(\d+\s*/\s*\d+\s*[\d.]+%)\s+(\d+\s*/\s*\d+\s*[\d.]+%)\s+(\d+\s*/\s*\d+\s*[\d.]+%)\s+(\d+\s*/\s*\d+\s*[\d.]+%)")
for row in pattern.findall(txt):
  print(f"| `{row[0]}` | {row[1]} | {row[2]} | {row[3]} | {row[4]} |")
