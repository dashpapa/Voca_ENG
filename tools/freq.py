"""단어가 실제로 얼마나 자주 쓰이는지 구해 tools/<레벨>_freq.json에 저장한다. (pip install wordfreq==3.1.1)
사용: python3 tools/freq.py b2 [--show]
값은 Zipf 점수(클수록 자주 쓰임, 3이면 100만 단어에 1번). 단어 번호는 바꾸지 않고 화면의 '자주 쓰는 순'에만 쓴다."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from wordfreq import zipf_frequency
from order import words
# 이름, 약자, 다른 단어와 철자가 겹쳐 점수가 부풀려진 단어의 보정값
FIX = {'times': 4.0, 'united': 4.0, 'means': 4.5, 'god': 5.0, 'western': 4.8, 'found': 3.8, 'march': 4.0, 'pa': 3.0, 'pi': 3.2, 'ram': 3.4, 'lance': 2.9, 'ling': 1.5, 'baker': 3.8, 'vice': 3.8, 'first person': 2.8, 'second person': 2.6, 'third person': 2.8, 'first language': 3.2, 'trying': 3.6, 'removed': 3.5, 'jersey': 3.7, 'premier': 3.8, 'con': 3.5, 'charter': 3.8, 'marvel': 3.2, 'grounds': 4.1, 'testament': 3.5, 'coupled': 3.6, 'violet': 3.4, 'stoke': 2.9, 'mark-up': 3.2,
    'fell': 2.4, 'harry': 1.8, 'catholic': 4.0, 'ford': 2.4, 'founder': 2.6, 'cant': 1.8, 'inter': 2.0, 'mar': 2.4, 'wan': 2.3, 'brook': 2.3, 'hale': 2.3, 'rue': 2.4, 'din': 2.5, 'concord': 2.6, 'hardy': 2.8, 'kindle': 2.5, 'badger': 2.5, 'nexus': 3.0, 'genesis': 3.2, 'parry': 2.3, 'set-off': 2.6, 'service of process': 2.2, 'natty': 2.0}
def z(w):
    h = w.split('/')[0]
    if h in FIX: return FIX[h]
    # 여러 단어로 된 말은 단어별 빈도로 어림한 값이라 실제보다 높게 나온다
    return round(max(zipf_frequency(x, 'en') - (1.2 if re.search('[ -]', x) else 0) for i, x in enumerate(w.split('/')) if not i or ' ' not in x), 2)
if __name__ == '__main__':
    lv = sys.argv[1]; v = [z(w) for w, _ in words(lv)]
    (pathlib.Path(__file__).parent / f'{lv}_freq.json').write_text(json.dumps(v) + '\n')
    if '--show' in sys.argv:
        print(' '.join(f'{w.replace(" ", "_")}{f}' for f, w in sorted(((f, w) for f, (w, _) in zip(v, words(lv))), reverse=True)))
    print(lv, len(v), '개, 0점', [w for f, (w, _) in zip(v, words(lv)) if not f])
