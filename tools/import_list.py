"""직접 준비한 목록(CSV: 번호, 단어, 품사 ...)을 tools/source/<이름>.tsv(단어, 품사)로 바꾼다. 줄 순서가 곧 단어 번호이므로 한 번 넣은 뒤에는 바꾸지 않는다.
사용: python3 tools/import_list.py gre 목록.csv"""
import csv, pathlib, sys
lv, f = sys.argv[1:3]; r = list(csv.reader(open(f, encoding='utf-8-sig')))[1:]
assert len({x[1].strip() for x in r}) == len(r), '같은 단어가 두 번 있음'
(pathlib.Path(__file__).parent / 'source' / f'{lv}.tsv').write_text('\n'.join(x[1].strip() + '\t' + x[2].replace(' ', '') for x in r) + '\n', encoding='utf-8'); print(lv, len(r))
