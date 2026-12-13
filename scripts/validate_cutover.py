#!/usr/bin/env python3
"""Post-Migration Cutover Validation."""
import argparse, sys, urllib.request

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--host", required=True)
    args = p.parse_args()
    try:
        with urllib.request.urlopen(f"https://{args.host}/healthz", timeout=8) as r:
            print(f"[PASS] HTTP {r.status}")
            sys.exit(0 if r.status == 200 else 1)
    except Exception as e:
        print(f"[FAIL] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
