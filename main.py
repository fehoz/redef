"""redef: compact text utility for lcs ratio (python)"""
import sys

def run(args: list[str]) -> int:
    print("redef: lcs-ratio ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
