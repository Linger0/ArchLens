#!/usr/bin/env python3
import getpass
import subprocess
import sys
from pathlib import Path


def main():
    if not sys.stdin.isatty():
        raise SystemExit('Run this command in a terminal to enter the token without echo')
    token = getpass.getpass('MinerU token (hidden): ').strip()
    if not token:
        raise SystemExit('Token cannot be empty')
    wrapper = Path(__file__).resolve().with_name('mineru.py')
    subprocess.run(
        [sys.executable, '-B', str(wrapper), 'auth'],
        input=token + '\n',
        text=True,
        check=True,
    )


if __name__ == '__main__':
    main()
