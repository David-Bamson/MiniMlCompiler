import subprocess
import sys


TESTS = [
    ("valid.miniml",            "pass",             "Valid MiniML program"),
    ("missing_start.miniml",    "ParseError",       "Missing START keyword"),
    ("target_is_feature.miniml","SemanticError",    "Target matches a feature"),
    ("bad_model.miniml",        "SemanticError",    "Unsupported model"),
    ("valid_execution.miniml",  "pass_execute",     "Full execution"),
    ("missing_csv.miniml",      "ExecutionError",   "Missing CSV file"),
]

def run_test(filename, expected, description):
    path = f"tests/{filename}"
    args = [sys.executable, "main.py", path]

    if expected in ("pass_execute", "ExecutionError"):
        args.append("--run")

    result = subprocess.run(args, capture_output=True, text=True)
    combined = result.stdout + result.stderr

    if expected == "pass":
        ok = "Compilation complete" in combined and "ERROR" not in combined
    elif expected == "pass_execute":
        ok = "Accuracy" in combined and "ERROR" not in combined
    else:
        ok = expected in combined

    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {description:40} expected: {expected}")
    if not ok:
        print(f"Output was:\n{combined}\n")
    return ok


def main():
    print("Running MiniML compiler test suite...\n")
    results = [run_test(*t) for t in TESTS]
    print(f"\n{sum(results)}/{len(results)} tests passed")

if __name__ == "__main__":
    main()