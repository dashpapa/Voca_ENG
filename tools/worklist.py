"""다른 AI나 사람에게 맡길 작업 목록을 만든다. (pip install cmudict)
사용: python3 tools/worklist.py c1        -> tools/todo/c1.tsv  (이미 쓴 단어는 빼고 남은 것만)
열: 번호, 단어(원본 줄의 맨 앞에 그대로 쓸 철자), 다른 철자, 품사, 발음기호 초안"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from order import words
from ipa import ipa, D
T = pathlib.Path(__file__).parent; lv = sys.argv[1]
TAG = {'noun': '명', 'verb': '동', 'adjective': '형', 'adverb': '부', 'preposition': '전', 'conjunction': '접', 'modal auxiliary': '동', 'pronoun': '대', 'determiner': '형', 'number': '수', 'interjection': '감'}
f = T / f'{lv}.txt'; done = sum(1 for l in open(f, encoding='utf-8') if l.strip() and l[0] != '#') if f.exists() else 0
(T / 'todo').mkdir(exist_ok=True); rows = ['번호\t단어\t다른 철자\t품사\t발음기호 초안']; blank = 0
for i, (w, pos) in enumerate(words(lv), 1):
    if i <= done: continue
    h, *alt = w.split('/'); ph = [D.get(t.lower()) for t in re.split('[ -]', h)]
    v = re.sub(r'^ˌ(ɪ[nm]?)ˈ', r'\1ˈ', ' '.join(ipa(p[0]) for p in ph)) if all(ph) else ''; blank += not v
    rows.append('\t'.join([str(i), h, ', '.join(alt), ', '.join(dict.fromkeys(TAG.get(p, p) for p in pos)), v]))
(T / 'todo' / f'{lv}.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8'); print(lv, len(rows) - 1, '개, 발음 초안 없음', blank)
