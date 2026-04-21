import argparse
import json

from axp.apl.pol.run_io import run_io


def mk_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="axp")
    p.add_argument("--task-id", default="t-cli-001")
    p.add_argument("--src-mod", required=True)
    p.add_argument("--dst-mod")
    p.add_argument("--via")
    p.add_argument("--has-db", action="store_true")
    p.add_argument("--has-sec", action="store_true")
    p.add_argument("--prod", action="store_true")
    return p


def run_cli(ns: argparse.Namespace) -> dict:
    chg = {
        "task_id": ns.task_id,
        "src_mod": ns.src_mod,
        "dst_mod": ns.dst_mod or ns.src_mod,
        "via": ns.via,
        "has_db": ns.has_db,
        "has_sec": ns.has_sec,
        "prod": ns.prod,
    }
    return run_io(chg)


def main() -> None:
    ns = mk_parser().parse_args()
    out = run_cli(ns)
    print(json.dumps(out, indent=2, sort_keys=True, default=str))


if __name__ == "__main__":
    main()
