"""B1 단어 순서. 시드를 고정했으므로 결과가 항상 같다. 시드와 정렬을 바꾸면 외운 기록이 어긋난다.
사용: python3 tools/order.py 300 400   -> 301~400번 단어와 품사 출력"""
import csv, random, sys, pathlib
S = pathlib.Path(__file__).parent / 'source'
L = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
def words():
    rows = []
    for f in ('cefrj-vocabulary-profile-1.5', 'octanove-vocabulary-profile-c1c2-1.0'):
        rows += csv.DictReader(open(S / f'{f}.csv', encoding='utf-8-sig'))
    low, got = {}, {}
    for x in rows:
        h = x['headword'].strip(); low[h] = min(low.get(h, 9), L.index(x['CEFR']))
    for x in rows:
        h = x['headword'].strip()
        if x['CEFR'] == 'B1' and low[h] == 2: got.setdefault(h, []).append(x['pos'].strip())
    w = sorted(got.items()); random.Random(2027).shuffle(w); return w
if __name__ == '__main__':
    a, b = map(int, sys.argv[1:3])
    for i, (w, p) in enumerate(words()[a:b], a + 1): print(i, w, ','.join(p), sep='\t')
