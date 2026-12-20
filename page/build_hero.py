"""Insert the 3D hero (page/hero.html) at the top of docs/index.html, with numbers from results.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    res = json.loads((ROOT / "results.json").read_text())
    data = {"config": res["config"], "false_alarms": res["false_alarms_per_shift"], "results": res["results"]}
    block = (ROOT / "page/hero.html").read_text().replace("__HERO__", json.dumps(data))
    idx = ROOT / "docs/index.html"
    s = re.sub(r"\n?<!--HERO3D-->.*?<!--/HERO3D-->\n?", "\n", idx.read_text(), flags=re.S)
    j = s.index(">", s.index("<body")) + 1
    idx.write_text(s[:j] + "\n<!--HERO3D-->\n" + block + "\n<!--/HERO3D-->\n" + s[j:])
    print("hero inserted")


if __name__ == "__main__":
    main()
