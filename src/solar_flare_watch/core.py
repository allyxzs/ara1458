"""Solar flare classification core (GOES A-B-C-M-X decade scale)."""
import math
BASES=[("X",1e-4),("M",1e-5),("C",1e-6),("B",1e-7),("A",1e-8)]
EFFECTS={
 "A":"Negligible at Earth; background-level brightening.",
 "B":"Negligible at Earth; minor ionospheric change at most.",
 "C":"Small; minor radio fade possible on the sunlit side.",
 "M":"Medium; brief radio blackouts (R1-R2) and minor radiation storm possible.",
 "X":"Large; wide radio blackouts (R3+) and radiation storms possible; CMEs more likely.",
}
DEMO_EVENTS=[
 {"time":"2026-12-18T01:12Z","flux":3.2e-7,"duration_min":18,"longitude":-62},
 {"time":"2026-12-18T03:40Z","flux":4.8e-6,"duration_min":26,"longitude":18},
 {"time":"2026-12-18T05:05Z","flux":2.3e-5,"duration_min":42,"longitude":-35},
 {"time":"2026-12-18T07:31Z","flux":8.1e-6,"duration_min":31,"longitude":44},
 {"time":"2026-12-18T09:58Z","flux":1.4e-4,"duration_min":57,"longitude":-12},
 {"time":"2026-12-18T12:20Z","flux":6.5e-7,"duration_min":14,"longitude":71},
]
def classify(flux):
    if not isinstance(flux,(int,float)) or isinstance(flux,bool) or flux<=0 or math.isnan(flux):
        raise ValueError("flux must be a positive number (W/m^2)")
    for letter,base in BASES:
        if flux>=base:
            mag=flux/base
            return {"class":letter,"magnitude":round(mag,1),"label":f"{letter}{mag:.1f}","flux":flux,"effects":EFFECTS[letter]}
    mag=flux/1e-8
    return {"class":"A","magnitude":round(mag,1),"label":f"A{mag:.1f}","flux":flux,"effects":EFFECTS["A"]}
def risk_note(letter,duration_min,longitude):
    if letter in ("M","X") and abs(longitude)<=45:
        return "higher"
    if letter in ("C","M") or duration_min>=60:
        return "moderate"
    return "low"
def analyze_event(ev):
    c=classify(float(ev["flux"]))
    dur=float(ev.get("duration_min",0)); lon=float(ev.get("longitude",0))
    if dur<0: raise ValueError("duration_min must be >= 0")
    if not -90<=lon<=90: raise ValueError("longitude must be within -90..90")
    return {**c,"duration_min":dur,"longitude":lon,"risk":risk_note(c["class"],dur,lon)}
def summarize(events):
    rows=[analyze_event(e) for e in events]
    if not rows: raise ValueError("at least one event is required")
    strongest=max(rows,key=lambda r:r["flux"])
    counts={k:sum(1 for r in rows if r["class"]==k) for k in "ABCMX"}
    return {"events":rows,"count":len(rows),"strongest":strongest["label"],"counts":counts,
            "mx_events":counts["M"]+counts["X"],
            "metrics":[len(rows),strongest["label"],counts["M"]+counts["X"]],
            "items":[{"label":r["label"],"value":round(math.log10(r["flux"])+8,2)} for r in rows]}
def demo():
    d=summarize(DEMO_EVENTS); d["reference_date"]="2026-12-18"; d["fictional"]=True; return d
def grafico_svg():
    rows=demo()["events"]; bars=[]
    for i,r in enumerate(rows):
        h=30+(math.log10(r["flux"])+8)*38; x=70+i*105
        bars.append(f'<rect x="{x}" y="{300-h:.1f}" width="58" height="{h:.1f}" rx="10" fill="#fb923c"/>'
                    f'<text x="{x+29}" y="326" text-anchor="middle" fill="#cbd5e1" font-size="15">{r["label"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360">'
      '<rect width="720" height="360" fill="#070b12"/>'
      '<text x="36" y="48" fill="#eef4ff" font-family="sans-serif" font-size="24" font-weight="700">ARA 1458 — Solar Flare Watch (demo)</text>'
      '<text x="36" y="76" fill="#94a3b8" font-family="sans-serif" font-size="14">Fictional events · bar height = log10 peak flux</text>'
      + "".join(bars) + "</svg>\n")
