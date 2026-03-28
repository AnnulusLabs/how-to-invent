"""how-to-invent CLI — the AGI maker ecosystem protocol."""
from __future__ import annotations
import argparse, json
from how_to_invent.core import get_protocol, create_invention, validate_invention, Invention

def cmd_protocol(args):
    p = get_protocol()
    if args.format == "json":
        print(json.dumps(p, indent=2))
    else:
        print(f"\n  {p['name']} v{p['version']}\n")
        for step in p["steps"]:
            print(f"  {step['step']}. {step['name']}")
            print(f"     {step['description'][:80]}...")
            print(f"     Output: {step['output']}\n")
        print("  Amplifiers:")
        for amp in p["amplifiers"]:
            print(f"    - {amp['name']}")
        print("\n  Principles:")
        for pr in p["principles"]:
            print(f"    - {pr}")

def cmd_validate(args):
    inv = Invention(
        name=args.name,
        frustration=args.frustration or "",
        user=args.user or "",
        current_hack=args.hack or "",
        flipped_assumption=args.flip or "",
        prototype=args.prototype or "",
        measure=args.measure or "",
    )
    issues = validate_invention(inv)
    if not issues:
        print(f"  {inv.name}: protocol complete. Ready for pitcrew.")
    else:
        print(f"  {inv.name}: {len(issues)} step(s) incomplete:")
        for i in issues:
            print(f"    - {i}")

def cmd_example(args):
    print(json.dumps({
        "name": "drift",
        "frustration": "Every diff tool shows what text changed but not what meaning changed",
        "user": "Developer reviewing dependency updates at 11 PM",
        "current_hack": "Read the full diff and mentally model semantic impact",
        "flipped_assumption": "What if the tool tracked meaning, not characters?",
        "prototype": "Sentence embeddings + cosine similarity on before/after",
        "measure": "Does the dev catch the semantic change in <10 seconds vs >2 minutes?",
        "status": "shipped",
        "pitcrew_verdict": "Passes. Hashing fallback needed for broken torch installs.",
    }, indent=2))

def build_parser():
    p = argparse.ArgumentParser(prog="how-to-invent",
        description="The AGI maker ecosystem protocol. How to build an autonomous invention system.")
    p.add_argument("--format", choices=["text", "json"], default="text")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("protocol", help="Show the full invention protocol")
    sub.add_parser("example", help="Show a worked example")
    v = sub.add_parser("validate", help="Validate an invention against the protocol")
    v.add_argument("name")
    v.add_argument("--frustration", default="")
    v.add_argument("--user", default="")
    v.add_argument("--hack", default="")
    v.add_argument("--flip", default="")
    v.add_argument("--prototype", default="")
    v.add_argument("--measure", default="")
    return p

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 0
    return {"protocol": cmd_protocol, "validate": cmd_validate, "example": cmd_example}[args.command](args)
