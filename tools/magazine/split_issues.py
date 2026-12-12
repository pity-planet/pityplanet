#!/usr/bin/env python3
"""Move articles between issues in one go and record slug redirects.

Usage:  python3 tools/magazine/split_issues.py plan.json [--apply]
plan.json: {"02": ["17", "22"], "03": ["00", "15"]}   (file-number prefixes inside content/issues/01 that go to that issue)
Without --apply only prints what would happen. With --apply it `git mv`s the files, creates content/issues/NN/ when missing
(issue.md must be added by hand from the editorial desk's text; a placeholder with draft: true is written if absent) and appends
{"01/slug": "02/slug"} to content/redirects.json, which build.py turns into stub pages at the old URLs.
"""
import json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
C = os.path.join(ROOT, 'content')


def main():
    plan = json.load(open(sys.argv[1], encoding='utf-8'))
    apply = '--apply' in sys.argv
    src = os.path.join(C, 'issues', '01')
    red_p = os.path.join(C, 'redirects.json')
    red = json.load(open(red_p, encoding='utf-8')) if os.path.exists(red_p) else {}
    files = {re.match(r'(\d+)-', f).group(1): f for f in os.listdir(src) if re.match(r'\d+-.+\.md$', f)}
    for num, nums in plan.items():
        dst = os.path.join(C, 'issues', num)
        for n in nums:
            f = files.get(n)
            if not f: print('MISSING', n); continue
            slug = re.match(r'\d+-(.+)\.md', f).group(1)
            print(f'01/{f} -> {num}/{f}   (/issues/01/{slug}/ -> /issues/{num}/{slug}/)')
            if apply:
                os.makedirs(dst, exist_ok=True)
                subprocess.check_call(['git', 'mv', os.path.join(src, f), os.path.join(dst, f)], cwd=ROOT)
                red[f'01/{slug}'] = f'{num}/{slug}'
        if apply and not os.path.exists(os.path.join(dst, 'issue.md')):
            open(os.path.join(dst, 'issue.md'), 'w', encoding='utf-8').write(f'---\ndraft: true\ntitle_ko: {int(num)}호\n---\n')
    if apply:
        json.dump(red, open(red_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        print('redirects:', len(red))


if __name__ == '__main__':
    main()
