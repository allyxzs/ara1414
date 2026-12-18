"""CLI: demo | notebook <file.json> | grafico <out.svg> | serve | --version"""
import json, sys
from . import __version__
from .core import DEMO, grafico_svg, notebook
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    args = [x for x in args if not x.startswith("--lang")]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = args[0]
    if cmd == "--version": print(f"ara1414 {__version__}")
    elif cmd == "demo": print(json.dumps(notebook(DEMO), indent=2, ensure_ascii=False))
    elif cmd == "notebook":
        with open(args[1], encoding="utf-8") as fh: data = json.load(fh)
        print(json.dumps(notebook(data), indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh: fh.write(grafico_svg())
        print(out)
    elif cmd == "serve":
        from .server import serve; serve()
    else:
        print(f"unknown command: {cmd}", file=sys.stderr); return 2
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
