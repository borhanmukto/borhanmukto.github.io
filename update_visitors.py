"""Get visitor totals by period, country and city from Google Analytics and write visitors.json.

Runs once a day in GitHub Actions (.github/workflows/visitors.yml). It signs in with
GitHub's own identity token, so there is no password or key to store.
"""
import datetime, json, os, pathlib, re, urllib.error, urllib.parse, urllib.request

PROPERTY = "486112085"
SINCE = datetime.date(2025, 4, 1)
PROVIDER = "//iam.googleapis.com/projects/531352042474/locations/global/workloadIdentityPools/github/providers/github"
ACCOUNT = "visitor-numbers@website-visitor-numbers.iam.gserviceaccount.com"
FILE = pathlib.Path(__file__).parent / "visitors.json"
PLACES = FILE.with_name("places.json")  # where each city is
SAME = {"Chittagong": "Chattogram"}  # Analytics uses both names for one city


def call(url, body=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, json.dumps(body).encode() if body else None, headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as answer:
            return json.load(answer)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{url.split('?')[0]} answered {e.code}: {e.read().decode()[:600]}")


def sign_in():
    """GitHub token -> Google token -> token of the read-only service account."""
    github = call(os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=" + urllib.parse.quote("https:" + PROVIDER, safe=""),
                  token=os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"])["value"]
    google = call("https://sts.googleapis.com/v1/token", {
        "grantType": "urn:ietf:params:oauth:grant-type:token-exchange", "audience": PROVIDER,
        "scope": "https://www.googleapis.com/auth/cloud-platform",
        "requestedTokenType": "urn:ietf:params:oauth:token-type:access_token",
        "subjectTokenType": "urn:ietf:params:oauth:token-type:jwt", "subjectToken": github})["access_token"]
    return call(f"https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/{ACCOUNT}:generateAccessToken",
                {"scope": ["https://www.googleapis.com/auth/analytics.readonly"], "lifetime": "600s"}, google)["accessToken"]


def report(token, since, until, dimensions, metrics):
    rows = call(f"https://analyticsdata.googleapis.com/v1beta/properties/{PROPERTY}:runReport", {
        "dateRanges": [{"startDate": since.isoformat(), "endDate": until.isoformat()}],
        "dimensions": [{"name": d} for d in dimensions], "metrics": [{"name": m} for m in metrics], "limit": 5000}, token).get("rows", [])
    return [[v["value"] for v in r.get("dimensionValues", [])] + [int(v["value"]) for v in r["metricValues"]] for r in rows]


def locate(name, region, country):
    """Latitude and longitude of a city, from places.json or else from Open-Meteo's free place search (GeoNames data)."""
    places = json.loads(PLACES.read_text())
    key = f"{name}|{region}|{country}"
    if key not in places:
        plain = re.sub("^(Municipality|City|Town) of ", "", name)
        found = call("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode(
            {"name": plain, "count": 50, "countryCode": country, "language": "en"})).get("results", [])
        found = [f for f in found if f.get("country_code") == country]
        inside = [f for f in found if region and f.get("admin1", "").lower() in (region.lower(), region.lower().removesuffix(" division"))]
        best = max(inside or ([] if region else found), key=lambda f: f.get("population") or 0, default=None)
        places[key] = [round(best["latitude"], 2), round(best["longitude"], 2)] if best else None
        PLACES.write_text(json.dumps(places, ensure_ascii=False, indent=0) + "\n")
    return places[key] or [None, None]


def period(ask, since, until, by, where=locate):
    """Totals, countries, cities and graph columns between two days. `by` is "date" or "yearMonth"."""
    both = ["activeUsers", "screenPageViews"]
    visitors, views = (ask(since, until, [], both) or [[0, 0]])[0]
    order = lambda p: (-p[-1], p[0])
    countries = sorted((c for c in ask(since, until, ["countryId", "country"], both[:1]) if c[2] and re.fullmatch("[A-Z]{2}", c[0])), key=order)
    unknown, cities = 0, {}
    for city, region, country, n in ask(since, until, ["city", "region", "countryId"], both[:1]):
        if city in ("(not set)", ""):
            unknown += n
        elif n:
            key = (SAME.get(city, city), "" if region == "(not set)" else region, country)
            cities[key] = cities.get(key, 0) + n
    cities = sorted(([*key, n, *where(*key)] for key, n in cities.items()), key=lambda c: (-c[3], c[0]))
    found = {k: [u, v] for k, u, v in ask(since, until, [by], both)}
    graph, day = [], since
    while day <= until:
        graph.append([f"{day:%Y-%m-%d}" if by == "date" else f"{day:%Y-%m}", *found.get(f"{day:%Y%m%d}" if by == "date" else f"{day:%Y%m}", [0, 0])])
        day = day + datetime.timedelta(days=1) if by == "date" else (day + datetime.timedelta(days=32)).replace(day=1)
    return dict(visitors=visitors, views=views, unknown=unknown, countries=countries, cities=cities, graph=graph)


def collect(ask, until, where=locate):
    year = datetime.date(until.year - 1, until.month + 1, 1) if until.month < 12 else datetime.date(until.year, 1, 1)
    return dict(updated=until.isoformat(), since=f"{SINCE:%Y-%m}",
                month=period(ask, until - datetime.timedelta(days=29), until, "date", where),  # the last 30 days
                year=period(ask, max(year, SINCE), until, "yearMonth", where),  # this month and the 11 before it
                total=period(ask, SINCE, until, "yearMonth", where))


def save(data):
    if data["total"]["visitors"] < json.loads(FILE.read_text())["total"]["visitors"] * 0.9:
        raise SystemExit("The new total is much lower than the saved one, so the saved numbers stay.")
    FILE.write_text(json.dumps(data, ensure_ascii=False).replace('"month":', '\n"month":').replace('"year":', '\n"year":').replace('"total":', '\n"total":') + "\n")


if __name__ == "__main__":
    token = sign_in()
    yesterday = datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=1)
    data = collect(lambda *a: report(token, *a), yesterday)
    save(data)
    total = data["total"]
    print(f"{total['visitors']} visitors, {total['views']} page views, {len(total['countries'])} countries, {len(total['cities'])} cities, up to {data['updated']}")
