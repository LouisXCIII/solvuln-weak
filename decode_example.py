"""Decode a dataset row back to tokens (and optionally rebuild the slice text from the source pack).
  python3 decode_example.py train.jsonl.gz vocab_v9.json [sources_dir]"""
import sys, json, gzip, os
rows = gzip.open(sys.argv[1], 'rt'); vocab = json.load(open(sys.argv[2]))['TOKEN']
rev = {i: t for t, i in vocab.items()}
r = json.loads(next(rows))
print('row_id:', r['row_id'], '| fn:', r.get('fn'), '| labels y:', r['y'])
print('tokens:', ' '.join(rev.get(i, '<unk>') for i in r['indices'][:80]), '...')
if len(sys.argv) > 3:
    p = os.path.join(sys.argv[3], r['content_sha256'] + '.sol')
    if os.path.exists(p):
        src = open(p, encoding='utf-8', errors='replace').read().split('\n')
        print('--- slice source lines ---')
        for ln in r['slice_lines'][:20]: print('%4d: %s' % (ln, src[ln - 1] if ln <= len(src) else ''))
