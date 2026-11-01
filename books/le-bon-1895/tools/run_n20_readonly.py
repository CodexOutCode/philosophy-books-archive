"""T01 safe entry point for the historical N20 checker without changing frozen N20 files.
The original checker has baked-in /workspace/shared paths. This wrapper supplies
absolute, locally discovered paths and requires an explicit source cache.
No files are written. --probe verifies configuration only, not N20 acceptance.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--source-root', type=Path, required=True,
                        help='Local source cache with primary-fr.html and paragraphs.json')
    parser.add_argument('--baseline', type=Path, required=True,
                        help='Existing N20 baseline JSON from the historical audit')
    parser.add_argument('--render-audit', type=Path)
    parser.add_argument('--artifacts', type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--probe', action='store_true',
                      help='Validate path inputs, do not execute old semantic assertions')
    mode.add_argument('--run', action='store_true',
                      help='Run the historical checker against supplied roots')
    args = parser.parse_args()
    book = args.book_root.resolve()
    src = args.source_root.resolve()
    baseline = args.baseline.resolve()
    original = book/'05-audit/N20/independent_check.py'
    required = [book/'00-control/TODO.md', original,
                src/'primary-fr.html', src/'paragraphs.json', baseline]
    if args.render_audit:
        required.extend([args.render_audit/'RENDER-MANIFEST.json', args.render_audit/'SVG-RENDER.json'])
    if args.artifacts:
        required.append(args.artifacts)
    missing = [str(f) for f in required if not f.is_file()]
    report = {'mode': 'probe-only' if args.probe else 'historical-check',
              'book_root': str(book), 'source_root': str(src),
              'baseline': str(baseline), 'required_checked': len(required),
              'missing': missing, 'old_checker_unchanged': True}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if missing:
        parser.exit(2, 'Required inputs missing; no historical checker was run.\n')
    if args.probe:
        return
    command = [sys.executable, str(original), '--book-root', str(book),
               '--source-root', str(src), '--baseline', str(baseline)]
    if args.render_audit:
        command += ['--render-audit', str(args.render_audit.resolve())]
    if args.artifacts:
        command += ['--artifacts', str(args.artifacts.resolve())]
    completed = subprocess.run(command, cwd=book, check=False)
    if completed.returncode:
        parser.exit(completed.returncode, 'Historical N20 assertions failed; no acceptance claimed.\n')

if __name__ == '__main__':
    main()
