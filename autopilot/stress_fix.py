"""Force dictionary stresses in a HolosTTS script and list unmarked words.
Usage: python3 stress_fix.py script.txt      (rewrites script.txt in place, prints changes and warnings)
Called automatically by voice_holos.py before synthesis."""
import re, sys, os
DICT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stress_dict.txt')
VOW = 'аеєиіїоуюяАЕЄИІЇОУЮЯ'
def load():
    d = {}
    for ln in open(DICT, encoding='utf-8'):
        ln = ln.strip()
        if ln and not ln.startswith('#'): d[ln.replace('+', '').lower()] = ln.lower()
    return d
def recase(src, form):
    out = list(form)
    letters = [ch for ch in src if ch != '+']; j = 0
    for i, ch in enumerate(out):
        if ch == '+': continue
        if j < len(letters) and letters[j].isupper(): out[i] = ch.upper()
        j += 1
    return ''.join(out)
def fix(text, d):
    changes, unmarked = [], set()
    def rep(m):
        w = m.group(0); base = w.replace('+', '').lower()
        if base in d:
            good = recase(w, d[base])
            if good != w: changes.append(f'{w} -> {good}')
            return good
        if '+' not in w and sum(ch in VOW for ch in w) >= 2: unmarked.add(w)
        return w
    return re.sub(r"[А-Яа-яІіЇїЄєҐґ'+]+", rep, text), changes, sorted(unmarked)
if __name__ == '__main__':
    p = sys.argv[1]; d = load()
    new, ch, um = fix(open(p, encoding='utf-8').read(), d)
    open(p, 'w', encoding='utf-8').write(new)
    print(f'stress_fix: {len(ch)} fixed' + (': ' + ', '.join(ch) if ch else ''))
    if um: print('WARNING unmarked words (add "+" or dictionary entries):', ', '.join(um))
