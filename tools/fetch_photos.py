"""photos/list.json にある写真を Wikimedia Commons から取ってきて photos/ に保存する。
GitHub Actions（.github/workflows/photos.yml）から動かす。すでにあるファイルは取り直さない。"""
import json, os, time, urllib.parse, urllib.request

UA = "euroheritage-photo-fetcher/1.0 (https://github.com/ma-jin-kun/euroheritage; educational site)"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(ROOT, "photos", "list.json"), encoding="utf-8"))
got = 0
failed = []
for it in items:
    dest = os.path.join(ROOT, it["path"])
    if os.path.exists(dest) and os.path.getsize(dest) > 1000:
        continue
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(it["file"]) + "?width=960"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            if len(data) < 1000:
                raise ValueError("too small")
            with open(dest, "wb") as f:
                f.write(data)
            got += 1
            break
        except Exception as e:
            print("retry", it["file"], e)
            time.sleep(5 * (attempt + 1))
    else:
        failed.append(it["file"])
    time.sleep(1)
print(f"downloaded {got}, failed {len(failed)}")
for f in failed:
    print("  failed:", f)
