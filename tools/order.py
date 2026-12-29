"""레벨별 단어 순서. 시드를 고정했으므로 결과가 항상 같다. 시드와 정렬을 바꾸면 외운 기록이 어긋난다.
사용: python3 tools/order.py b1 300 400   -> B1 301~400번 단어와 품사 출력"""
import csv, random, sys, pathlib
S = pathlib.Path(__file__).parent / 'source'
L = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
# 원자료의 오타와 품사 오류. 순서를 정한 뒤에 고치므로 번호는 그대로다.
SPELL = {'chauffer': 'chauffeur', 'unscathing': 'unscathed'}
POS = {'paramedic': ['noun'], 'referent': ['noun'], 'ow': ['interjection'], 'repaint': ['verb'], 'blurt': ['verb'], 'traverse': ['verb'], 'prance': ['verb'], 'hone': ['verb'], 'refresh': ['verb'], 'exaggerate': ['verb'], 'trample': ['verb'], 'roam': ['verb'], 'ravage': ['verb'], 'bombard': ['verb'], 'anticancer': ['adjective'], 'verse': ['noun'], 'pandemic': ['noun'],
       'quirky': ['adjective'], 'durable': ['adjective'], 'eclectic': ['adjective'], 'jersey': ['noun'], 'repute': ['noun'], 'overdraft': ['noun'], 'enviable': ['adjective'], 'automatic': ['adjective'], 'chauffeur': ['noun', 'verb']}
KO = {'명': 'noun', '동': 'verb', '형': 'adjective', '부': 'adverb', '전': 'preposition', '접': 'conjunction'}
def words(level='b1'):
    # 직접 준비한 목록(legal, gre)은 받은 순서 그대로 쓴다
    if level in ('legal', 'gre'): return [(w, [KO[c] for c in p.split(',')]) for w, p in (l.split('\t') for l in open(S / f'{level}.tsv', encoding='utf-8').read().splitlines())]
    lv = level.upper()
    rows = []
    for f in ('cefrj-vocabulary-profile-1.5', 'octanove-vocabulary-profile-c1c2-1.0'):
        rows += csv.DictReader(open(S / f'{f}.csv', encoding='utf-8-sig'))
    low, got = {}, {}
    for x in rows:
        h = x['headword'].strip(); low[h] = min(low.get(h, 9), L.index(x['CEFR']))
    for x in rows:
        h = x['headword'].strip()
        if x['CEFR'] == lv and low[h] == L.index(lv): got.setdefault(h, []).append(x['pos'].strip())
    w = sorted(got.items()); random.Random(2027).shuffle(w)
    out = []
    for h, p in w:
        h = SPELL.get(h, h); p = POS.get(h) or [x for x in dict.fromkeys(p) if x]; out.append((h, p))
    return out
if __name__ == '__main__':
    a, b = map(int, sys.argv[2:4])
    for i, (w, p) in enumerate(words(sys.argv[1])[a:b], a + 1): print(i, w, ','.join(p), sep='\t')
