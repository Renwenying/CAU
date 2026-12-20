"""Build the shared XeLaTeX book from any working directory (standard library only)."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition', choices=('all', 'color', 'print'), default='all')
    parser.add_argument('--figures', action='store_true', help='Rebuild and copy all vector figure PDFs')
    parser.add_argument('--plan', action='store_true', help='Print commands without writing or compiling')
    parser.add_argument('--build-root', default='build/release', help='Relative ASCII output directory')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = Path(args.build_root)
    if output.is_absolute() or '..' in output.parts or not str(output).isascii():
        parser.error('--build-root must be a relative ASCII path without parent traversal')
    engine = shutil.which('xelatex')
    if not engine:
        parser.error('XeLaTeX is not on PATH; install TeX Live or MiKTeX with the documented packages')

    def run(source, destination, pass_number):
        command = [engine, '-no-shell-escape', '-interaction=nonstopmode',
                   '-halt-on-error', f'-output-directory={destination.as_posix()}', source]
        print(f'[{pass_number}] cwd={root}\n' + subprocess.list2cmdline(command), flush=True)
        if args.plan:
            return
        (root / destination).mkdir(parents=True, exist_ok=True)
        # Keep build-generated temporary files in this project, not system Temp.
        task_temp = root / output / 'temp'
        task_temp.mkdir(parents=True, exist_ok=True)
        task_env = os.environ.copy()
        task_env.update(TEMP=str(task_temp), TMP=str(task_temp),
                        POWERSHELL_TELEMETRY_OPTOUT='true',
                        DOTNET_CLI_TELEMETRY_OPTOUT='1', VSCODE_TELEMETRY_LEVEL='off')
        completed = subprocess.run(command, cwd=root, capture_output=True, env=task_env)
        transcript = root / destination / (Path(source).stem + f'.pass-{pass_number}.txt')
        transcript.write_bytes(completed.stdout + completed.stderr)
        if completed.returncode:
            print((completed.stdout + completed.stderr).decode('utf-8', errors='replace')[-6000:])
            raise SystemExit(completed.returncode)

    if args.figures:
        for source in sorted((root / 'figures').glob('*.tex')):
            destination = output / 'figure-build'
            run(source.relative_to(root).as_posix(), destination, 1)
            if not args.plan:
                shutil.copyfile(root / destination / (source.stem + '.pdf'), source.with_suffix('.pdf'))
    editions = ('color', 'print') if args.edition == 'all' else (args.edition,)
    for edition in editions:
        for pass_number in range(1, 4):
            run(f'main-{edition}.tex', output / f'final-{edition}', pass_number)
    if not args.plan:
        print('Build complete. Run check-notes.py and audit-project.py before delivery.')


if __name__ == '__main__':
    main()
