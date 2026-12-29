# Voca_ENG

B1, B2, C1, 법률 용어(Legal) 300개, GRE 1,600개 영어 단어장 웹앱입니다. 밀어서 넘기는 전체화면 단어장, 스크랩, 단어표, 테스트 모드, 예문 카드(발음기호, 한글 발음, 음성), 간격 반복 복습, 진도 기록이 있습니다.
빌드 없이 GitHub Pages에서 열립니다. 학습 기록은 브라우저에만 저장됩니다.

## 출처

- 레벨 자료: The CEFR-J Wordlist Version 1.5. Compiled by Yukio Tono, Tokyo University of Foreign Studies. ([olp-en-cefrj](https://github.com/openlanguageprofiles/olp-en-cefrj))
- Octanove Vocabulary Profile C1/C2 1.0, Octanove Labs, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (`tools/source/`, C1 단어 목록과 단어별 최저 레벨에 사용. C1 데이터(`tools/c1.txt`, `data-c1.js`)는 같은 라이선스를 따름)
- 법률 용어와 GRE 단어 목록: 저장소 주인이 준비한 목록 (`tools/source/legal.tsv`, `gre.tsv`). 법률 용어의 뜻도 받은 것을 썼음
- 발음기호: CMU Pronouncing Dictionary를 바탕으로 변환하고 일부 수정
- 음성: Kokoro 82M (Apache 2.0) 합성 음성
- 자주 쓰는 순서: [wordfreq](https://github.com/rspeer/wordfreq) 3.1.1 (Robyn Speer, 데이터 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/))의 빈도를 바탕으로 일부 보정 (`tools/*_freq.json`과 데이터 파일의 `FREQ`는 같은 라이선스를 따름)
- 뜻(법률 용어 제외), 예문, 번역, 한글 발음: Claude 작성
