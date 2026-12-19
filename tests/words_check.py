"""Checks every example in src/words.js against real CPython (outputs with '(if you type X)' are run with that input)."""
import re, json, subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'src', 'words.js'), encoding='utf-8').read()
arr = src[src.index('const GLOSSARY = [') + len('const GLOSSARY = '):src.index('];\nconst STUDY_TIPS') + 1]
rows = json.loads(node := subprocess.run(['node', '-e', 'console.log(JSON.stringify(' + arr + '))'], capture_output=True, text=True).stdout)
bad = 0
for g, w, _, code, shows, _ in rows:
    m = re.search(r'\(if you type (.+?)\)', shows); stdin = m.group(1) + '\n' if m else ''
    want = re.sub(r'\s*\(if you type .+?\)', '', shows)
    r = subprocess.run([sys.executable, '-c', code], input=stdin, capture_output=True, text=True)
    got = r.stdout.rstrip('\n') if r.returncode == 0 else '💥 ' + r.stderr.strip().splitlines()[-1].split(':')[0]
    got = '\n'.join(l.rstrip() for l in got.split('\n')); want = '\n'.join(l.rstrip() for l in want.split('\n'))
    if got != want: bad += 1; print('MISMATCH', w, repr(got), '!=', repr(want))
print(len(rows), 'words checked,', bad, 'mismatches'); sys.exit(1 if bad else 0)
