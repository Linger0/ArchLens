#!/usr/bin/env python3
import os
import shutil
import sys
from pathlib import Path


def main():
    workspace = Path.cwd().resolve()
    runtime = workspace / '.mineru'
    binary_path = shutil.which('mineru-open-api')
    if binary_path is None:
        raise SystemExit('System MinerU CLI is not installed or is not in PATH')
    binary = Path(binary_path)
    if binary.resolve().is_relative_to(workspace):
        raise SystemExit('Use the system MinerU CLI, not a workspace binary')
    for location in (runtime, runtime / 'config.yaml'):
        if not location.resolve().is_relative_to(workspace):
            raise SystemExit('MinerU paths must remain inside the workspace')

    arguments = sys.argv[1:]
    if arguments and arguments[0] == 'update':
        raise SystemExit('Updating the system MinerU CLI is not allowed from this workspace')
    for index, argument in enumerate(arguments):
        output = None
        if argument in ('-o', '--output') and index + 1 < len(arguments):
            output = arguments[index + 1]
        elif argument.startswith('--output='):
            output = argument.split('=', 1)[1]
        elif argument.startswith('-o') and len(argument) > 2:
            output = argument[2:].removeprefix('=')
        if output is not None:
            destination = Path(output).expanduser()
            if not destination.is_absolute():
                destination = workspace / destination
            if not destination.resolve().is_relative_to(workspace):
                raise SystemExit('MinerU output must remain inside the workspace')

    os.umask(0o077)
    environment = os.environ.copy()
    environment.pop('MINERU_TOKEN', None)
    environment.pop('MINERU_API_KEY', None)
    environment.update({
        'HOME': str(workspace),
        'MINERU_SOURCE': 'mineru-document-extractor-workspace',
    })
    os.chdir(workspace)
    os.execve(binary, [str(binary), *arguments], environment)


if __name__ == '__main__':
    main()
