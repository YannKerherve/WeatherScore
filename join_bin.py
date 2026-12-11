#by yann le 111226 1640 LT
import argparse
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("parts_dir")
    p.add_argument("--dest", required=True)
    a = p.parse_args()

    d = Path(a.parts_dir)
    m = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    h = hashlib.sha256()
    with open(a.dest, "wb") as out:
        for part in m["parts"]:  # ordre du manifest
            data = (d / part["name"]).read_bytes()
            if hashlib.sha256(data).hexdigest() != part["sha256"]:
                raise SystemExit(f"Morceau corrompu : {part['name']}")
            out.write(data)
            h.update(data)
    if h.hexdigest() != m["sha256"]:
        raise SystemExit("SHA-256 du fichier reconstruit différent : échec")
    print(f"OK : {a.dest} reconstruit et vérifié ({m['total_size']} octets)")


if __name__ == "__main__":
    main()
