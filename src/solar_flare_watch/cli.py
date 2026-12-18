import json, sys
from pathlib import Path
from . import __version__
from .core import analyze_event, demo, grafico_svg, summarize
from .server import serve
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in args:
        i=args.index("--lang"); lang=args[i+1] if i+1<len(args) else "en"; del args[i:i+2]
    if not args or args[0] in ("-h","--help"):
        print("Usage: ara1458 demo|classify <flares.json>|grafico [path]|serve|--version [--lang en|pt|es]"); return 0
    cmd=args[0]
    if cmd=="--version": print(f"ara1458 {__version__}"); return 0
    if cmd=="demo":
        d=demo(); print("ARA 1458 — Solar Flare Watch (demo, 2026-12-18, fictional)")
        for e in d["events"]: print(f"- {e['label']:<6} flux {e['flux']:.2e} W/m2 · {e['duration_min']:.0f} min · lon {e['longitude']:+.0f} · risk {e['risk']}")
        print(f"{d['count']} events · strongest {d['strongest']} · M/X events {d['mx_events']}"); return 0
    if cmd=="classify":
        data=json.loads(Path(args[1]).read_text())
        events=data["events"] if isinstance(data,dict) else data
        print(json.dumps(summarize(events),indent=2)); return 0
    if cmd=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"; Path(out).write_text(grafico_svg()); print(out); return 0
    if cmd=="serve": serve(); return 0
    print(f"unknown command: {cmd}",file=sys.stderr); return 2
