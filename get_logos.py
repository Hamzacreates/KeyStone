# Optional: run once on your PC (with internet), next to index.html, before building.
# Puts the logos inside the app, so they show even on a first launch with no internet.
import base64, json, re, urllib.request
h = open("index.html", encoding="utf-8").read()
def get(d):
    r = urllib.request.urlopen(f"https://www.google.com/s2/favicons?domain={d}&sz=128", timeout=20)
    return "data:image/png;base64," + base64.b64encode(r.read()).decode()
logos = {}
for d in json.loads(re.search(r"const DOMAINS=(\{.*?\});", h).group(1)).values():
    try: logos[d] = get(d)
    except Exception as e: print("skipped", d, e)
for d in ["google.com", "bitwarden.com"]:
    h = h.replace(f"https://www.google.com/s2/favicons?domain={d}&sz=128", get(d))
h = h.replace("<head>", "<head><script>window.LOGOS=" + json.dumps(logos) + "</script>", 1)
open("index.html", "w", encoding="utf-8").write(h)
print("embedded", len(logos), "logos")
