"""tools/<레벨>.txt를 끝까지 읽고 문제를 모두 알려 준다. 사용: python3 tools/check.py c1"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from order import words
TAG = {'noun': '명', 'verb': '동', 'adjective': '형', 'adverb': '부', 'preposition': '전', 'conjunction': '접', 'modal auxiliary': '동', 'pronoun': '대', 'determiner': '형', 'number': '수', 'interjection': '감'}
lv = sys.argv[1]; W = words(lv); err = []; warn = []; seen = {}; n = 0
for l in open(pathlib.Path(__file__).parent / f'{lv}.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    if n >= len(W): err.append(f'{n+1}번: 목록보다 줄이 많음'); break
    n += 1; w, pos = W[n-1]; h, _, r = l.rstrip('\n').partition('='); c = r.split('|')
    if h != w.split('/')[0]: err.append(f'{n}번: "{w.split("/")[0]}" 자리에 "{h}"가 있음'); continue
    if len(c) != 5 or not all(x.strip() for x in c): err.append(f'{n}번 {h}: 칸이 5개가 아니거나 비어 있음'); continue
    m, ex, ko, ph, han = c; parts = m.split('/')
    if any(not re.match(r'[명동형부전접대관수감] \S', x) for x in parts): err.append(f'{n}번 {h}: 품사 표기가 잘못됨 ({m})'); continue
    if {x[0] for x in parts} != {TAG.get(p, '?') for p in pos}: warn.append(f'{n}번 {h}: 목록의 품사는 {", ".join(pos)}인데 {m}')
    if not re.search('[.?!"]$', ex): warn.append(f'{n}번 {h}: 예문이 문장 부호로 끝나지 않음')
    if not any(v.lower()[:max(3, len(v)-2)] in ex.lower() for v in w.split('/')): warn.append(f'{n}번 {h}: 예문에 단어가 안 보임 ({ex})')
    if len(ex.split()) > 14: warn.append(f'{n}번 {h}: 예문이 김 ({len(ex.split())}단어)')
    if re.search('[A-Za-z]', han): err.append(f'{n}번 {h}: 한글 발음에 영문자가 있음')
    if re.search('[가-힣]', ex + ph) or not re.search('[가-힣]', ko): err.append(f'{n}번 {h}: 예문, 번역, 발음기호의 자리가 바뀐 듯함')
    if ex in seen: warn.append(f'{n}번 {h}: {seen[ex]}번과 예문이 같음')
    seen[ex] = n
print(f'{lv}: {n}/{len(W)}개. 고쳐야 할 것 {len(err)}, 확인할 것 {len(warn)}')
print('\n'.join(['[오류] ' + x for x in err] + ['[확인] ' + x for x in warn]))
sys.exit(bool(err))
