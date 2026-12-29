#!/usr/bin/env python3
"""Generate a private resume from a JSON profile, then build and check it."""
import argparse
import sys

from build_and_check import build
from render_profile import add_profile_arguments, create as create_draft


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_profile_arguments(parser)
    parser.add_argument("--pages", type=int, default=1, help="required page count (default: 1)")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be positive")

    try:
        source = create_draft(args).resolve()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))

    print(f"Wrote editable source to {source}", flush=True)
    try:
        build(source, source.parent / "build", args.pages)
    except (OSError, ValueError) as error:
        print(f"The resume check failed. {error}", file=sys.stderr)
        print(
            f"After resolving the issue, rerun build_and_check.py on the source with --pages {args.pages}.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
