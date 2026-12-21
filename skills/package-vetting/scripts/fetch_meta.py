#!/usr/bin/env python3
"""Collect objective trust signals about a package BEFORE it is installed.

Usage: python fetch_meta.py <ecosystem> <package> [<version>]
  ecosystem: npm | pypi | crates
Prints one JSON object: raw facts + automatic red/yellow flags.
Only reads public registry APIs. Never downloads or runs package code.
Network failures are reported inside the JSON ("errors") instead of crashing,
so the caller can fall back to web search.
"""
import difflib, json, sys, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone

UA = {"User-Agent": "package-vetting-skill/1.0"}
POPULAR = {
    "npm": "react react-dom lodash express axios chalk commander debug moment typescript webpack vue next jquery request async underscore bluebird uuid dotenv eslint prettier jest mocha tslib zod prisma rxjs socket.io cors body-parser mongoose redux colors glob minimist yargs fs-extra rimraf semver nodemon passport jsonwebtoken bcrypt bcryptjs ws puppeteer playwright vite rollup babel-core".split(),
    "pypi": "requests numpy pandas flask django urllib3 boto3 setuptools pip six pytest scipy matplotlib pillow pyyaml cryptography sqlalchemy beautifulsoup4 selenium tensorflow torch scikit-learn fastapi pydantic openai anthropic jinja2 click colorama certifi httpx aiohttp lxml psycopg2 redis celery paramiko".split(),
    "crates": "serde tokio rand clap regex reqwest anyhow thiserror hyper tracing log syn quote futures chrono itertools once_cell axum diesel sqlx".split(),
}
THRESH = {"npm": (1000, 10000), "pypi": (1000, 10000), "crates": (500, 5000)}  # weekly dl: (red, yellow-ish floor)

def get(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def post(url, body, timeout=15):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={**UA, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def days_ago(iso):
    try:
        d = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if d.tzinfo is None: d = d.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - d).days
    except Exception:
        return None

def _dl(a, b):
    """Damerau-Levenshtein (optimal string alignment) distance."""
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1): d[i][0] = i
    for j in range(len(b) + 1): d[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            c = 0 if a[i - 1] == b[j - 1] else 1
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[-1][-1]

def lookalikes(eco, name):
    n = name.lower().split("/")[-1]
    norm = lambda x: x.replace("-", "").replace("_", "").replace(".", "")
    out = []
    for p in POPULAR[eco]:
        if p == n: return []  # it IS the popular one
        # separator swap, or 1 edit/transposition (2 for long names), ignoring very short names
        if norm(n) == norm(p) or (len(n) >= 4 and _dl(n, p) <= (1 if len(n) < 9 else 2)):
            out.append(p)
    return out

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    eco, name = sys.argv[1].lower(), sys.argv[2]
    eco = {"pip": "pypi", "cargo": "crates"}.get(eco, eco)
    res = {"ecosystem": eco, "package": name, "facts": {}, "flags": [], "errors": []}
    F, flags, errs = res["facts"], res["flags"], res["errors"]

    def flag(level, msg): flags.append({"level": level, "msg": msg})

    try:
        if eco == "npm":
            q = urllib.parse.quote(name, safe="@")
            d = get(f"https://registry.npmjs.org/{q}")
            latest = d.get("dist-tags", {}).get("latest")
            ver = (sys.argv[3] if len(sys.argv) > 3 else latest)
            v = d.get("versions", {}).get(ver, {})
            t = d.get("time", {})
            F.update(latest=latest, checked_version=ver, created=t.get("created"), last_modified=t.get("modified"),
                     age_days=days_ago(t.get("created", "")), versions=len(d.get("versions", {})),
                     maintainers=[m.get("name") for m in d.get("maintainers", [])],
                     license=v.get("license"), repository=(v.get("repository") or d.get("repository") or {}),
                     deprecated=v.get("deprecated"), description=d.get("description"))
            scripts = v.get("scripts", {}) or {}
            hooks = {k: scripts[k] for k in ("preinstall", "install", "postinstall", "prepare") if k in scripts}
            F["install_scripts"] = hooks
            F["dependencies"] = list((v.get("dependencies") or {}).keys())
            F["has_signature_or_provenance"] = bool((v.get("dist") or {}).get("attestations"))
            try:
                dl = get(f"https://api.npmjs.org/downloads/point/last-week/{q}")
                F["weekly_downloads"] = dl.get("downloads")
            except Exception as e: errs.append(f"downloads: {e}")
            if hooks: flag("yellow", f"Runs code at install time: {list(hooks)} (inspect them before installing)")
        elif eco == "pypi":
            d = get(f"https://pypi.org/pypi/{urllib.parse.quote(name)}/json")
            info = d["info"]; rel = d.get("releases", {})
            uploads = sorted(f["upload_time_iso_8601"] for fs in rel.values() for f in fs if f.get("upload_time_iso_8601"))
            F.update(latest=info.get("version"), description=info.get("summary"), license=info.get("license"),
                     author=info.get("author"), maintainer=info.get("maintainer"),
                     project_urls=info.get("project_urls"), home_page=info.get("home_page"),
                     created=uploads[0] if uploads else None, last_modified=uploads[-1] if uploads else None,
                     age_days=days_ago(uploads[0]) if uploads else None, versions=len(rel),
                     yanked=info.get("yanked"), requires_dist=info.get("requires_dist"))
            try:
                dl = get(f"https://pypistats.org/api/packages/{urllib.parse.quote(name.lower())}/recent")
                F["weekly_downloads"] = dl.get("data", {}).get("last_week")
            except Exception as e: errs.append(f"downloads (pypistats): {e}")
            sdist_only = all(f.get("packagetype") == "sdist" for f in rel.get(info.get("version"), [])) if rel.get(info.get("version")) else False
            if sdist_only: flag("yellow", "Only a source distribution (setup.py runs on install, no wheel)")
        elif eco == "crates":
            d = get(f"https://crates.io/api/v1/crates/{urllib.parse.quote(name)}")
            c = d["crate"]
            F.update(latest=c.get("max_version"), description=c.get("description"), created=c.get("created_at"),
                     last_modified=c.get("updated_at"), age_days=days_ago(c.get("created_at", "")),
                     versions=len(d.get("versions", [])), weekly_downloads=None, total_downloads=c.get("downloads"),
                     recent_downloads=c.get("recent_downloads"), repository=c.get("repository"), license=(d["versions"][0].get("license") if d.get("versions") else None))
            F["weekly_downloads"] = (c.get("recent_downloads") or 0) // 13  # recent = last 90 days
        else:
            print(json.dumps({"error": "ecosystem must be npm | pypi | crates"})); sys.exit(2)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            flag("red", f"Package '{name}' does not exist in {eco}. If an AI or a tutorial suggested it, it may be a hallucinated name that an attacker could register (slopsquatting).")
        else: errs.append(f"registry: HTTP {e.code}")
    except Exception as e:
        errs.append(f"registry: {e}")

    # Known malware / vulnerabilities from the OSV database (includes OpenSSF malicious-packages 'MAL-' IDs)
    osv_eco = {"npm": "npm", "pypi": "PyPI", "crates": "crates.io"}[eco]
    try:
        o = post("https://api.osv.dev/v1/query", {"package": {"name": name, "ecosystem": osv_eco}})
        vulns = o.get("vulns", [])
        mal = [v["id"] for v in vulns if v["id"].startswith("MAL-")]
        F["osv_total_advisories"] = len(vulns)
        F["osv_malware_ids"] = mal
        if mal: flag("red", f"Listed as MALWARE in OSV/OpenSSF: {mal}")
    except Exception as e:
        errs.append(f"osv: {e}")

    # Heuristic flags
    if F.get("latest"):
        age, dl, ver = F.get("age_days"), F.get("weekly_downloads"), F.get("versions")
        red, _ = THRESH[eco]
        if dl is not None and dl < red: flag("red" if dl < red // 10 else "yellow", f"Very low usage: ~{dl} downloads/week")
        if age is not None and age < 30: flag("red", f"Brand new package: {age} days old")
        elif age is not None and age < 180: flag("yellow", f"Young package: {age} days old")
        if ver == 1: flag("yellow", "Only one published version")
        if F.get("deprecated") or F.get("yanked"): flag("red", "Marked deprecated/yanked by its maintainer")
        if eco == "npm" and not F.get("repository"): flag("yellow", "No source repository linked")
        if eco == "pypi" and not (F.get("project_urls") or F.get("home_page")): flag("yellow", "No project/source URL")
        if not F.get("license"): flag("yellow", "No license declared")
        la = lookalikes(eco, name)
        if la: flag("red", f"Name is one character/separator away from popular package(s): {la} (typosquat risk)")
    print(json.dumps(res, ensure_ascii=False, indent=2, default=str))

if __name__ == "__main__":
    main()
