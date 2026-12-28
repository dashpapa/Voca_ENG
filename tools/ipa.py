import cmudict,re,json
M=dict(AA='ɑː',AE='æ',AH='ʌ',AO='ɔː',AW='aʊ',AY='aɪ',B='b',CH='tʃ',D='d',DH='ð',EH='e',ER='ɜːr',EY='eɪ',F='f',G='ɡ',HH='h',IH='ɪ',IY='iː',JH='dʒ',K='k',L='l',M='m',N='n',NG='ŋ',OW='oʊ',OY='ɔɪ',P='p',R='r',S='s',SH='ʃ',T='t',TH='θ',UH='ʊ',UW='uː',V='v',W='w',Y='j',Z='z',ZH='ʒ')
ON={'P L','P R','B L','B R','T R','D R','K L','K R','G L','G R','F L','F R','TH R','S P','S T','S K','S M','S N','S L','S W','K W','G W','T W','D W','SH R','S P R','S T R','S K R','S K W','S P L','K Y','P Y','B Y','M Y','F Y','HH Y','V Y'}
D=cmudict.dict()
def ipa(ph):
  o=[];n=sum(p[-1].isdigit() for p in ph)
  for i,p in enumerate(ph):
    if p[-1].isdigit():
      b,s=p[:-1],p[-1];v=M[b]
      if s=='0':v={'AH':'ə','ER':'ər','IY':'i'}.get(b,v)
      if s!='0' and n>1:
        j=len(o)
        while j>0 and not o[j-1][0][-1].isdigit():
          c=' '.join(x[0] for x in o[j-1:]);k=len(o)-j+1
          if k==1 and o[j-1][0]!='NG' or c in ON:j-=1
          else:break
        o.insert(j,('_',"ˈ" if s=='1' else "ˌ"))
      o.append((p,v))
    else:o.append((p,M[p]))
  return ''.join(x[1] for x in o)
if __name__=='__main__':
  W=[json.loads(l.rstrip(',\n'))[0] for l in open('app/data.js',encoding='utf-8') if l.startswith('["')]
  for i,w in enumerate(W):
    h=w.split(' / ')[0].lower();r=[]
    for t in re.split('[ -]',h):r.append('|'.join(dict.fromkeys(ipa(x) for x in D.get(t,[]))) or '??')
    print(i+1,h,' '.join(r),end=' ; ')
