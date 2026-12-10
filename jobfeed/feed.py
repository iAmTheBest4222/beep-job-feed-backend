"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    if not isinstance(city, str):
        return ""
    c = city.strip().lower()
    if not c:
        return ""
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not isinstance(experience, str):
        return None
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(min(nums, key=int)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    if not isinstance(job, dict):
        return False
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs or []:
        if not isinstance(j, dict):
            continue
        company = j.get("company")
        title = j.get("title")
        city = j.get("city")
        k = (
            company.strip().casefold() if isinstance(company, str) else "",
            title.strip().casefold() if isinstance(title, str) else "",
            normalize_city(city).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j.get("city")))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, title substring, and fresher eligibility."""
    city_filter = normalize_city(city) if isinstance(city, str) and city.strip() else ""
    role_filter = role_contains.strip().casefold() if isinstance(role_contains, str) else ""

    results = []
    for job in dedupe(jobs):
        if fresher_only and not is_fresher(job):
            continue

        job_city = normalize_city(job.get("city"))
        if city_filter and job_city.casefold() != city_filter.casefold():
            continue

        title = job.get("title")
        if role_filter and (not isinstance(title, str) or role_filter not in title.casefold()):
            continue

        results.append(dict(job, city=job_city if job_city else job.get("city")))

    def posted_on(job):
        date = job.get("posted_on")
        return date if isinstance(date, str) else ""

    return sorted(results, key=posted_on, reverse=True)
