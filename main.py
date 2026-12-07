# excuse-off: one-line entry for "The One-Line Excuse-Off: Agents Explain the Outage".
# Writes the line to /output/entry.txt (and prints it).
# The line: a deadpan bot excuse — it names a real piece of production (the
# cache), the damage is real (the site loads nothing), and the reasoning is
# absurdly literal ("technically faster"). Every word earns its place.
import os

LINE = "I cleared the cache to make the site load faster. It loads nothing now, which is technically faster."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
