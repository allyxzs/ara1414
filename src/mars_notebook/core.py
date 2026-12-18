"""Mars sol conversion, seasons and weather-log summary (stdlib only)."""
import datetime, math

SOL_SECONDS = 88775.244  # 24h 39m 35.244s
SEASONS = [(0,"Northern spring"),(90,"Northern summer"),(180,"Northern autumn"),(270,"Northern winter")]

def parse_instant(text):
    t = text.strip().replace("Z", "+00:00")
    dt = datetime.datetime.fromisoformat(t)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(datetime.timezone.utc)

def mars_sol_date(dt):
    jd = dt.timestamp() / 86400.0 + 2440587.5
    return (jd - 2405522.0028779) / 1.0274912517

def solar_longitude(msd):
    # Approximate Ls from MSD (Allison & McEwen style, simplified).
    return (270.3863 + 0.52403840 * msd) % 360.0

def season_for_ls(ls):
    name = SEASONS[0][1]
    for start, label in SEASONS:
        if ls >= start:
            name = label
    return name

def convert(text):
    dt = parse_instant(text)
    msd = mars_sol_date(dt)
    frac = msd - math.floor(msd)
    mtc_seconds = frac * 86400
    hh = int(mtc_seconds // 3600); mm = int((mtc_seconds % 3600) // 60); ss = int(mtc_seconds % 60)
    ls = solar_longitude(msd)
    return {
        "date_utc": dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "msd": round(msd, 4),
        "sol": int(math.floor(msd)),
        "mtc": f"{hh:02d}:{mm:02d}:{ss:02d}",
        "solar_longitude_ls": round(ls, 2),
        "season_north": season_for_ls(ls),
        "sol_length": "24h 39m 35s",
        "sols_per_martian_year": 668.6,
    }

def assess_entry(e):
    tmin = float(e["temp_min_c"]); tmax = float(e["temp_max_c"])
    if tmax < tmin:
        raise ValueError("temp_max_c must be >= temp_min_c")
    pressure = float(e.get("pressure_pa", 600)); wind = float(e.get("wind_ms", 0))
    notes = []
    if tmax > 0: notes.append("above freezing at peak (rare, equatorial noon)")
    if wind >= 20: notes.append("strong wind: dust lifting possible")
    elif wind >= 10: notes.append("fresh breeze by Martian standards")
    if pressure < 500: notes.append("low pressure: high altitude or seasonal CO2 cycle")
    elif pressure > 800: notes.append("high pressure: deep basin conditions")
    return {"temp_range_c": round(tmax - tmin, 1), "temp_mean_c": round((tmin + tmax) / 2, 1),
            "pressure_pa": pressure, "wind_ms": wind, "notes": notes}

def notebook(data):
    out = {}
    if data.get("date"):
        out.update(convert(str(data["date"])))
    entries = data.get("entries") or []
    if entries:
        assessed = [assess_entry(e) for e in entries]
        out["entries"] = len(entries)
        out["coldest_c"] = min(float(e["temp_min_c"]) for e in entries)
        out["warmest_c"] = max(float(e["temp_max_c"]) for e in entries)
        out["mean_pressure_pa"] = round(sum(x["pressure_pa"] for x in assessed) / len(assessed), 1)
        out["peak_wind_ms"] = max(x["wind_ms"] for x in assessed)
        out["mean_daily_range_c"] = round(sum(x["temp_range_c"] for x in assessed) / len(assessed), 1)
        out["log"] = assessed
    elif "temp_min_c" in data:
        out["entry"] = assess_entry(data)
    return out

DEMO = {"date": "2026-12-18T00:00:00Z", "entries": [
    {"sol": 1, "temp_min_c": -82, "temp_max_c": -21, "pressure_pa": 605, "wind_ms": 8},
    {"sol": 2, "temp_min_c": -78, "temp_max_c": -18, "pressure_pa": 610, "wind_ms": 12},
    {"sol": 3, "temp_min_c": -75, "temp_max_c": -14, "pressure_pa": 618, "wind_ms": 22},
    {"sol": 4, "temp_min_c": -80, "temp_max_c": -19, "pressure_pa": 612, "wind_ms": 6},
]}

def grafico_svg():
    rows = DEMO["entries"]; w, h = 900, 420; parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
        '<rect width="900" height="420" fill="#0a0a0f"/>',
        '<text x="40" y="44" fill="#f4f4f5" font-family="sans-serif" font-size="24">Mars Weather Notebook — demo temperature range per sol (°C)</text>']
    for i, e in enumerate(rows):
        x = 90 + i * 190
        y_top = 340 - (e["temp_max_c"] + 90) * 2.4
        y_bot = 340 - (e["temp_min_c"] + 90) * 2.4
        parts.append(f'<rect x="{x}" y="{y_top:.1f}" width="90" height="{y_bot-y_top:.1f}" rx="10" fill="#ef4444" opacity="0.85"/>')
        parts.append(f'<text x="{x}" y="372" fill="#d4d4d8" font-family="sans-serif" font-size="16">sol {e["sol"]}</text>')
        parts.append(f'<text x="{x}" y="{y_top-10:.1f}" fill="#fca5a5" font-family="sans-serif" font-size="15">{e["temp_max_c"]}°</text>')
        parts.append(f'<text x="{x}" y="{y_bot+22:.1f}" fill="#93c5fd" font-family="sans-serif" font-size="15">{e["temp_min_c"]}°</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
