"""
Lists open marketing roles from every company board in boards.txt, newest first.
Title and place filters only. Each role still has to be checked against CLAUDE.md.

Usage: python templates/find_roles.py            roles from the last 21 days
       python templates/find_roles.py --older    open roles older than 21 days
"""
import concurrent.futures as cf, datetime, json, re, subprocess, sys, time
from pathlib import Path
from zoneinfo import ZoneInfo

WANT = re.compile(r"social|content|creator|influencer|creative strat|creative tech|brand|integrated|growth|viral|marketing manager|marketing lead|campaign|community|lifecycle|editorial|ai marketing|storytell", re.I)
SKIP = re.compile(r"product market|product manager|engineer|designer|moderat|counsel|director|\bvp\b|vice president|head of|chief|\bintern\b|internship|\bsales\b|account exec|account manager|recruit|software|scientist|analyst|accounting|developer|partner market|field market|demand gen|account based|temporary|founding|data center|social work|\(contract", re.I)
# Edit PLACE, ABROAD and US for the cities you want.
PLACE = re.compile(r"san francisco|bay area|\bsf\b|new york|\bnyc?\b|menlo|palo alto|mountain view|san mateo|redwood|sunnyvale|san jose|cupertino|oakland|brooklyn|remote", re.I)
ABROAD = re.compile(r"canada|india\b|\buk\b|united kingdom|london|emea|germany|brazil|mexico|poland|ireland|europe|apac|australia|spain|france|japan|china|shanghai|taipei|korea|singapore", re.I)
US = re.compile(r"san francisco|new york|menlo|palo alto|mountain view|san mateo|redwood|sunnyvale|san jose|cupertino|oakland|bay area|united states|\busa?\b", re.I)

def get(url):
    for wait in (0, 5, 20):
        time.sleep(wait)
        raw = subprocess.run(["curl", "-s", "--max-time", "30", url], capture_output=True, text=True).stdout
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        if isinstance(data, list) or data.get("jobs") is not None:
            return data
    return None

def jobs(item):
    system, name = item
    if system == "greenhouse":
        d = get(f"https://boards-api.greenhouse.io/v1/boards/{name}/jobs")
        rows = d and [(j["title"], j["location"]["name"], (j.get("first_published") or "")[:10], "", j["absolute_url"]) for j in d["jobs"]]
    elif system == "ashby":
        d = get(f"https://api.ashbyhq.com/posting-api/job-board/{name}?includeCompensation=true")
        rows = d and [(j["title"], (j.get("location") or "") + (" (remote)" if j.get("isRemote") else ""), j["publishedAt"][:10],
                       f"{(j.get('compensation') or {}).get('compensationTierSummary') or 'pay not listed'}, {j.get('employmentType') or ''}", j["jobUrl"]) for j in d["jobs"] if j.get("isListed", True)]
    else:
        d = get(f"https://api.lever.co/v0/postings/{name}?mode=json")
        rows = d and [(j["text"], (j.get("categories") or {}).get("location") or "", datetime.date.fromtimestamp(j["createdAt"] / 1000).isoformat(),
                       (j.get("categories") or {}).get("commitment") or "", j["hostedUrl"]) for j in d]
    return name, rows

def main():
    older = "--older" in sys.argv
    today = datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date()
    boards = []
    for line in (Path(__file__).parent / "boards.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            system, names = line.split(":", 1)
            boards += [(system, n) for n in names.split()]
    failed, hits = [], []
    with cf.ThreadPoolExecutor(8) as pool:
        for name, rows in pool.map(jobs, boards):
            if rows is None:
                failed.append(name)
                continue
            for title, place, date, extra, url in rows or []:
                title, place = title or "", place or ""
                if not WANT.search(title) or SKIP.search(title) or re.search(r"parttime|part-time|\bcontract|intern\b", extra, re.I):
                    continue
                if place and (not PLACE.search(place) or (ABROAD.search(place + " " + title) and not US.search(place))):
                    continue
                age = (today - datetime.date.fromisoformat(date)).days if date else 999
                if (age > 21) == older:
                    hits.append((age, name, title, place or "place not listed", extra, url))
    for age, *rest in sorted(hits):
        print(f"{age}d" if age != 999 else "no date", *rest, sep=" | ")
    print(f"\n{len(hits)} possible roles from {len(boards) - len(failed)} of {len(boards)} boards. Didn't open: {', '.join(failed) or 'none'}")

main()
