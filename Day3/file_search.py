#!/usr/bin/env python3
"""Search for a file by name under one or more folders.

Examples:
    python file_search.py report.pdf
    python file_search.py "*.conf" /etc /usr/local
"""

import argparse
import fnmatch
import os
import sys


def search(pattern: str, roots: list[str]):
    """Yield the full path of every file whose name matches the pattern."""
    for root in roots:
        for folder, _, files in os.walk(root):
            for name in fnmatch.filter(files, pattern):
                yield os.path.join(folder, name)


def main() -> int:
    parser = argparse.ArgumentParser(description="Search for files by name.")
    parser.add_argument("pattern", help='file name or wildcard, such as "*.log"')
    parser.add_argument("roots", nargs="*", default=[os.path.expanduser("~")],
                        help="folders to search (default: your home folder)")
    args = parser.parse_args()

    found = 0
    for path in search(args.pattern, args.roots):
        print(path)
        found += 1
    if not found:
        print("File not found.")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
