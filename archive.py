"""Merge votes cached on ntfy.sh (kept there ~12h) into archive.json so results persist."""
import json, urllib.request
TOPIC = "fsgiz-8cb3ed3a9d087446"
with open("archive.json") as f:
    arch = json.load(f)
known = {m["id"] for m in arch}
req = urllib.request.Request(f"https://ntfy.sh/{TOPIC}/json?poll=1&since=all", headers={"User-Agent": "survey-archiver"})
with urllib.request.urlopen(req, timeout=30) as r:
    for line in r.read().decode().splitlines():
        if not line.strip():
            continue
        m = json.loads(line)
        if m.get("event") == "message" and m["id"] not in known:
            arch.append({"id": m["id"], "time": m["time"], "message": m.get("message", "")})
            known.add(m["id"])
arch.sort(key=lambda m: m["time"])
with open("archive.json", "w") as f:
    json.dump(arch, f, ensure_ascii=False, indent=0)
print(len(arch), "messages archived")
