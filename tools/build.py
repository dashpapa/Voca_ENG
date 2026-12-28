"""tools/b1.txt -> data.js, 그리고 아직 없는 음성(a/gN.mp3, 10단어씩).
사용: python3 tools/build.py            data.js만 다시 만든다
      python3 tools/build.py --audio    새 단어의 음성도 만든다 (아래 준비 필요)
      python3 tools/build.py --redo 3   3번 묶음(21~30번)의 음성을 다시 만든다
음성 준비: pip install sherpa-onnx==1.13.8 numpy, ffmpeg,
  https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-en-v0_19.tar.bz2 를 받아 풀고
  KOKORO=/경로/kokoro-en-v0_19 환경 변수로 지정한다. (sherpa-onnx 2.x는 이 모델과 맞지 않았다)"""
import json, os, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from order import words
R = pathlib.Path(__file__).parent.parent; T = R / 'tools'
TAG = {'noun': '명', 'verb': '동', 'adjective': '형', 'adverb': '부', 'preposition': '전', 'conjunction': '접', 'modal auxiliary': '동', 'pronoun': '대', 'determiner': '형', 'number': '수', 'interjection': '감'}
order = words(); rows = []
for l in open(T / 'b1.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    h, r = l.rstrip('\n').split('=', 1); r = r.split('|'); w, pos = order[len(rows)]
    assert len(r) == 5, f'칸 수가 다름: {l}'
    assert h == w.split('/')[0], f'{len(rows)+1}번은 {w}인데 {h}가 있음'
    if {m[0] for m in r[0].split('/')} != {TAG.get(p, '?') for p in pos}: print('품사 확인:', w, pos, r[0])
    rows.append([' / '.join(w.split('/')), *r])
off = json.load(open(T / 'b1_audio.json'))
redo = int(sys.argv[2]) if '--redo' in sys.argv else 0
if '--audio' in sys.argv or redo:
    import numpy as np, sherpa_onnx as s
    M = os.environ['KOKORO'] + '/'
    tts = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=M+'model.onnx', voices=M+'voices.bin', tokens=M+'tokens.txt', data_dir=M+'espeak-ng-data'), num_threads=2)))
    def say(t, speed):
        a = tts.generate(t, sid=1, speed=speed); y = np.array(a.samples, dtype=np.float32); r = a.sample_rate
        k = np.where(np.abs(y) > .008)[0]; y = y[max(0, k[0]-int(.04*r)):k[-1]+int(.1*r)]
        return y * (.7 / np.abs(y).max()), r
    for g in range(0, len(rows), 10):
        if redo and g // 10 + 1 != redo or not redo and len(off) >= min(g + 10, len(rows)): continue
        buf, pos, new = [], 0, []
        for w in rows[g:g+10]:
            o = []
            for t, sp in ((w[0].split(' / ')[0] + '.', .85), (w[2], .92)):
                y, r = say(t, sp); gap = np.zeros(int(.3*r), dtype=np.float32); buf += [gap, y]
                o += [round((pos+len(gap))/r, 2), round((pos+len(gap)+len(y))/r, 2)]; pos += len(gap) + len(y)
            new.append(o)
        buf.append(np.zeros(int(.3*r), dtype=np.float32))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(r), '-ac', '1', '-i', '-', '-b:a', '40k', str(R / f'a/g{g//10+1}.mp3')], input=np.concatenate(buf).astype(np.float32).tobytes(), check=True)
        off[g:g+10] = new; json.dump(off, open(T / 'b1_audio.json', 'w')); print(f'g{g//10+1}.mp3')
out = [w + ([off[i]] if i < len(off) else []) for i, w in enumerate(rows)]
(R / 'data.js').write_text('// tools/build.py가 만든 파일. 직접 고치지 말고 tools/b1.txt를 고친다.\n// [단어, 품사와 뜻, 예문, 번역, 발음기호, 한글 발음, [단어 시작, 끝, 예문 시작, 끝](초)]\n'
    f'const TOTAL={len(order)};\nconst WORDS=[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in out) + '\n];\n', encoding='utf-8')
print(len(out), '단어,', sum(len(x) == 7 for x in out), '개에 음성 있음')
