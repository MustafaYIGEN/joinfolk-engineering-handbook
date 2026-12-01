r"""Ledger working-tree merge for packets that commit only their own ledger hunks (the OPS-STAGING-EDGE-1 / EDGE-1b / AUTH-1 / EDGE-2 method).

After a packet commits its own ledger write (HEAD = HEAD~1 + this write only), this script carries that write's delta into the handbook working
tree. The working tree holds other sessions' uncommitted hunks.
  base   = HEAD~1        mine = HEAD        theirs = the working tree
JSON (CHECKLIST.json, EVIDENCE_INDEX.json):
  - added keys, changed leaves, appended list items (appended after theirs);
  - 'updated_at' moved by both sides: the later value wins, and my before-copy key records theirs;
  - a string leaf that mine extends by a suffix while theirs inserted whole tokens into it (the node token chain): theirs + my suffix, and my
    before-copy key records theirs.
HANDOFF.md / DECISIONS.md: theirs (= the base plus pure line insertions) + my appended bytes. CHECKLIST.md: re-rendered.

THEIRS-RESTORED CHECK (LEDGER-COMMIT-3, F-AUTH1-1): after the merge, removing exactly my additions from the merged object must give back their
working tree as equal objects AND equal bytes. If it does not, the script stops before it writes anything. In the EDGE-1b and AUTH-1 copies the
assert sat inside a comment, but the line still printed "theirs restored exactly by removing mine: True".

Usage:  python -I -X utf8 merge_ledger.py --expect-subject "[ledger] P +ops-staging-edge-2 DEPLOYED" [--handbook C:/dev/joinfolk-engineering-handbook]
Tests:  python -I -X utf8 test_merge_ledger.py
"""
import argparse, copy, difflib, json, subprocess, sys

REL = 'release/joinfolk-v3-closure'
NL = b'\n'


class TheirsNotRestored(AssertionError):
    """Removing my additions from the merged tree did not give back their working tree byte for byte."""


def load(raw): return json.loads(raw.decode('utf-8-sig'))


def dumps_like(raw, o):
    asc = all(c < 128 for c in raw)
    return (json.dumps(o, indent=2, ensure_ascii=asc) + '\n').encode('utf-8')


def token_insertions(base, theirs):
    """True when theirs = base with one or more whole-token insertions (base kept whole and in order; nothing removed or replaced)."""
    if len(theirs) <= len(base): return False
    a, b = base.split(' '), theirs.split(' ')
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    return all(o[0] in ('equal', 'insert') for o in ops) and any(o[0] == 'insert' for o in ops)


def merge(w, h, b, path, fixes):
    """Apply the delta h -> b to w (in place). Return the undo list. 'fixes' collects (obj, before_key, theirs_value) re-pointings."""
    undo = []
    if isinstance(b, dict):
        assert isinstance(h, dict) and isinstance(w, dict) and all(k in b for k in h), path
        for k in b:
            if k not in h:
                assert k not in w, ('theirs has the key mine adds', path + '/' + k)
                w[k] = copy.deepcopy(b[k]); undo.append(('pop', w, k))
            elif b[k] != h[k]:
                if isinstance(b[k], (dict, list)) and type(h[k]) is type(b[k]) and type(w.get(k)) is type(b[k]):
                    undo += merge(w[k], h[k], b[k], path + '/' + k, fixes)
                elif k == 'updated_at' and w.get(k) != h[k] and isinstance(w.get(k), str) and isinstance(b[k], str):
                    old = w[k]; w[k] = max(old, b[k]); undo.append(('set', w, k, old))
                    bk = [x for x in b if x.startswith('updated_at_before_') and x not in h]
                    assert len(bk) == 1, bk
                    fixes.append((w, bk[0], old))
                elif (isinstance(b[k], str) and isinstance(h[k], str) and b[k].startswith(h[k]) and isinstance(w.get(k), str)
                      and w[k] != h[k] and token_insertions(h[k], w[k])):
                    old = w[k]; w[k] = old + b[k][len(h[k]):]; undo.append(('set', w, k, old))
                    bk = [x for x in b if x.startswith(k + '_before_') and x not in h]
                    assert len(bk) == 1, bk
                    fixes.append((w, bk[0], old))
                else:
                    assert w.get(k) == h[k], ('theirs changed a leaf mine changes', path + '/' + k)
                    w[k] = copy.deepcopy(b[k]); undo.append(('set', w, k, h[k]))
    elif isinstance(b, list):
        assert isinstance(h, list) and isinstance(w, list) and len(b) >= len(h) and len(w) >= len(h), path
        for i in range(len(h)):
            if b[i] != h[i]:
                if isinstance(b[i], (dict, list)) and type(h[i]) is type(b[i]) and type(w[i]) is type(b[i]):
                    undo += merge(w[i], h[i], b[i], path + '[%d]' % i, fixes)
                else:
                    assert w[i] == h[i], ('theirs changed an item mine changes', path + '[%d]' % i)
                    w[i] = copy.deepcopy(b[i]); undo.append(('set', w, i, h[i]))
        extra = copy.deepcopy(b[len(h):])
        if extra: w.extend(extra); undo.append(('trim', w, len(extra)))
    return undo


def run_undo(undo):
    for u in reversed(undo):
        if u[0] == 'pop': u[1].pop(u[2])
        elif u[0] == 'set': u[1][u[2]] = u[3]
        else: del u[1][-u[2]:]


def check_theirs_restored(restored, theirs_obj, theirs_raw, path):
    """The restored check: equal objects and equal bytes. Raises TheirsNotRestored."""
    if restored != theirs_obj:
        raise TheirsNotRestored('removing my additions does not give theirs back (objects differ): ' + path)
    if dumps_like(theirs_raw, restored) != theirs_raw:
        raise TheirsNotRestored('removing my additions does not give theirs back (bytes differ): ' + path)


def merge_json(h_raw, b_raw, w_raw, path):
    """Return (merged bytes, my change count, re-pointed before-copy count). Theirs-restored check enforced."""
    W = load(w_raw); assert dumps_like(w_raw, W) == w_raw, 'their round-trip differs: ' + path
    H, B = load(h_raw), load(b_raw)
    h2 = copy.deepcopy(H); merge(h2, H, B, path, [])
    assert h2 == B, 'the delta does not reproduce mine from the base: ' + path
    fixes = []; M = copy.deepcopy(W); undo = merge(M, H, B, path, fixes)
    for (obj, bk, old) in fixes: obj[bk] = old  # the before-copy key was added by mine ('pop' in undo), so the undo removes it again
    out = dumps_like(w_raw, M)
    R = load(out)  # the written bytes, checked below
    run_undo(undo)
    check_theirs_restored(M, W, w_raw, path)
    # independent byte proof on the written bytes: theirs merged with mine again must give the same bytes
    fixes3 = []; M3 = copy.deepcopy(W); merge(M3, H, B, path, fixes3)
    for (obj, bk, old) in fixes3: obj[bk] = old
    if M3 != R: raise TheirsNotRestored('the written bytes are not the merge of theirs and mine: ' + path)
    return out, len(undo), len(fixes)


def merge_appended_text(h_raw, b_raw, w_raw, path):
    """theirs + my appended bytes; theirs may only insert lines into the base. Theirs-restored check enforced."""
    assert b_raw.startswith(h_raw), ('mine is not the base + an appended block', path)
    mine_add = b_raw[len(h_raw):]
    ops = difflib.SequenceMatcher(None, h_raw.split(NL), w_raw.split(NL), autojunk=False).get_opcodes()
    bad = [o for o in ops if o[0] not in ('equal', 'insert')]
    assert not bad, ('theirs deletes or replaces base lines', path, bad[:3])
    assert w_raw.endswith(NL), path
    out = w_raw + mine_add
    restored = out[:len(out) - len(mine_add)] if mine_add else out
    if restored != w_raw or not out.endswith(mine_add):
        raise TheirsNotRestored('removing my appended bytes does not give theirs back: ' + path)
    return out, len(mine_add), sum(1 for o in ops if o[0] == 'insert')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--expect-subject', required=True, help='prefix of the HEAD subject (this packet\'s own ledger commit)')
    ap.add_argument('--handbook', default='C:/dev/joinfolk-engineering-handbook')
    a = ap.parse_args(argv)
    HB = a.handbook

    def git(*args, raw=False):
        r = subprocess.run(['git', '-C', HB] + list(args), capture_output=True, check=True)
        return r.stdout if raw else r.stdout.decode('utf-8').strip()

    assert git('log', '-1', '--format=%s').startswith(a.expect_subject), 'HEAD is not this packet\'s ledger commit'
    assert git('diff', '--cached', '--name-only') == '', 'the index is not clean'
    CH = [p for p in git('diff', '--name-only', 'HEAD~1', 'HEAD').split('\n') if p]
    assert CH and all(p.startswith(REL + '/') for p in CH), CH
    assert not any(p.startswith('10_Status/') for p in CH), CH
    out, READ = {}, {}
    for p in CH:
        if p.endswith('CHECKLIST.md'): continue  # rendered below
        h, b = git('show', 'HEAD~1:' + p, raw=True), git('show', 'HEAD:' + p, raw=True)
        w = open(HB + '/' + p, 'rb').read(); READ[p] = w
        if p.endswith('.json'):
            out[p], n, nf = merge_json(h, b, w, p)
            print(p, 'merged: my changes', n, '| before-copy keys re-pointed to theirs', nf, '| theirs restored exactly by removing mine: checked')
        elif p.endswith('HANDOFF.md') or p.endswith('DECISIONS.md'):
            out[p], n, ins = merge_appended_text(h, b, w, p)
            print(p, 'theirs = the base + %d inserted blocks; + my %d appended bytes; theirs restored exactly by removing mine: checked' % (ins, n))
        else:
            raise SystemExit('unexpected changed file: ' + p)
    for p, data in out.items():
        assert open(HB + '/' + p, 'rb').read() == READ[p], 'the working tree changed during the merge (another session wrote): ' + p
    for p, data in out.items():
        open(HB + '/' + p, 'wb').write(data)
    R = HB + '/' + REL
    r = subprocess.run(['node', 'render-checklist.mjs'], cwd=R, capture_output=True, text=True, encoding='utf-8'); print('render rc', r.returncode, r.stdout.strip()[:120])
    g = subprocess.run(['node', 'evaluate-gates.mjs'], cwd=R, capture_output=True, text=True, encoding='utf-8')
    print('gates on the working tree rc', g.returncode, 'valid', '"valid": true' in g.stdout)
    print(git('status', '--short'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
