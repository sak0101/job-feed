"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

# "navi mumbai" -> "Mumbai" removed: Navi Mumbai is a separate city and caused false duplicates.
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi"}

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


def load(path=DEFAULT_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _canonical_url(url):
    """Drop utm_* tracking params and fragments so the same link compares equal."""
    if not url:
        return ""
    p = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith("utm_")]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/"), urlencode(query), ""))


def _key(job):
    return (
        job["company"].strip().lower(),
        job["title"].strip().lower(),
        normalize_city(job["city"]).lower(),
        _canonical_url(job.get("url")),
    )


def dedupe(jobs):
    """Remove the same post listed twice (case-insensitive, ignores tracking params)."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter by city and title substring (case-insensitive), newest first."""
    if fresher_only:
        pool = fresher_feed(jobs)
    else:
        pool = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        want = normalize_city(city).lower()
        pool = [j for j in pool if j["city"].lower() == want]
    if role_contains and role_contains.strip():
        q = role_contains.strip().lower()
        pool = [j for j in pool if q in j["title"].lower()]
    pool.sort(key=lambda j: j.get("id", ""))
    pool.sort(key=lambda j: j.get("posted_on", ""), reverse=True)
    return pool
