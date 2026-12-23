import sys
from pathlib import Path

from sloperator.runner import check_program, run_program


def main(argv: list[str]) -> int:
    should_check = False
    paths: list[str] = []
    for arg in argv[1:]:
        if arg == "--check":
            should_check = True
        elif arg.startswith("-"):
            print(f"unknown option '{arg}'", file=sys.stderr)
            print("usage: uv run sloperator.py [--check] <file.slop>", file=sys.stderr)
            return 2
        else:
            paths.append(arg)
    if len(paths) != 1:
        print("usage: uv run sloperator.py [--check] <file.slop>", file=sys.stderr)
        return 2

    path = Path(paths[0])
    try:
        source = path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"could not read '{path}': {error.strerror}", file=sys.stderr)
        return 2

    error = check_program(source) if should_check else run_program(source, sys.stdout)
    if error is not None:
        sys.stdout.flush()
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
