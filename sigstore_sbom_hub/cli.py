import argparse, json
from sigstore_sbom_hub import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="Sigstore-SBOM-Hub", description="Gera/verifica SBOM CycloneDX.")
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate"); g.add_argument("dir")
    ve = sub.add_parser("verify"); ve.add_argument("sbom"); ve.add_argument("dir")
    args = p.parse_args(argv)
    if args.cmd == "generate":
        print(json.dumps(core.generate(args.dir), indent=2))
    else:
        sbom = json.load(open(args.sbom))
        print("VERIFY", "PASS" if core.verify(sbom, args.dir) else "FAIL")
    return 0
