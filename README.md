<img src="figures/cover.png" width="100%" alt="KLIB2. 밤 9시 41분, 하나스퀘어 열람실. 친구가 앉은 86번 맞은편을 찾아보세요. 왼쪽은 기존 화면, 오른쪽은 개선한 화면입니다.">

# KLIB2 · 고려대학교 도서관 앱 사용성 연구

**2024년 3월–6월**　고려대학교 인간공학 팀 프로젝트<br>
**금강산**　사용자 조사 · 예약 과정 분석 · Figma 프로토타입 디자인

[화면 7쌍 비교하기](study/KLIB2.zip?raw=true) <sub>ZIP을 풀고 KLIB2.html 열기</sub>　 ·　 [팀 발표 장표 17장](study/README.md)　 ·　 [실험 결과](#빠른-예약은-얼마나-빨랐을까)

## 친구가 창가 쪽에 앉아 있다고 했다

저녁 9시 41분. 친구는 하나스퀘어 열람실 B구역 86번에 앉아 있다. 친구 자리에 시간이 얼마나 남았는지 확인하고, 마주 보는 자리를 세 시간 동안 배정받아야 한다. [실험에서 학생들에게 준 과제다.](study/slides/17.png)

두 배치도에서 86번과 87번은 똑같이 위아래로 붙어 있다. 그런데 왼쪽 화면만 보고 열람실에 들어가면 어느 쪽으로 걸어가야 할까?

<details>
<summary>표지에 있는 두 배치도를 원본 크기로 보기</summary>

<p align="center">
<img src="figures/prototype/seat-grid.png" width="37%" alt="배치도 기존 화면">　<img src="figures/prototype/seat-layout.png" width="37%" alt="배치도 개선 화면">
</p>

</details>

![발표자료 9쪽. 기존 배치도와 실제 책상 배열에 입구, 창문, 기둥을 표시한 개선 배치도](study/slides/09.png)

[설문에 답한 31명 중 13명](study/slides/39.png)이 가장 불편한 점으로 실제 좌석 위치를 꼽았다. 우리 팀은 실제 책상 방향대로 좌석을 배치하고 입구와 기둥, 창문을 그려 넣었다. 입구로 들어가 기둥을 지나 오른쪽 창가를 보면 **86번 바로 위가 87번**이다.

### 86번을 누르면 바로 아래 자리가 가려졌다

<p align="center">
  <img src="figures/prototype/seat-lookup.png" width="30%" alt="기존 화면. 86번 아래의 좌석 위로 종료 시각 안내가 뜬다.">　<img src="figures/prototype/seat-layout.png" width="30%" alt="개선 배치도. 오른쪽 아래 책상에 86번과 87번이 마주 보고 있다.">　<img src="figures/prototype/seat-left.png" width="30%" alt="개선 화면에서 86번을 눌렀을 때 책상 아래에 00시 34분까지라고 표시된다.">
</p>

왼쪽은 기존 화면에서 86번을 누른 순간이다. 오른쪽 두 장은 배치도를 바꾼 뒤, 같은 자리를 누르기 전과 후다. **00:34까지**라는 안내를 책상 밖에 두니 맞은편 번호도 함께 읽힌다.

<details>
<summary><strong>세 시간을 설정하는 동안 내가 고른 자리는 어떻게 보일까?</strong></summary>

발표 장표에 쓴 예시는 89번이다. 아래에서 이용 시간을 조절하는 동안에도 선택한 자리를 확인할 수 있게 주황색으로 표시했다.

<p align="center">
<img src="figures/prototype/seat-choice-old.png" width="37%" alt="기존 사용 시간 선택 화면">　<img src="figures/prototype/seat-choice-new.png" width="37%" alt="개선 화면. 89번에 선택 색상이 남아 있다.">
</p>

[발표자료 10쪽에서 보기](study/slides/10.png)

</details>

## 새벽 4시 반에 스터디룸을 빌리려면

다음 과제는 5월 13일 새벽 4시 반부터 7시 반까지 B101B를 예약하는 일이었다. [예약 과정을 그려 보니](study/slides/08.png) 날짜를 고르는 순간부터 완료까지 아홉 단계였다. 그중 첫 화면과 시간을 고르는 화면을 다시 살펴봤다.

<p align="center">
<img src="figures/prototype/date-new.png" width="30%" alt="앱을 연 날짜인 5월 13일이 입력된 개선 화면">　<img src="figures/time-before.png" width="30%" alt="기존 화면에서 시작 시각 04시 30분을 고른 상태">　<img src="figures/time-after.png" width="30%" alt="개선 화면에서 오전과 시작 지점, 선택 구간을 표시한 모습">
</p>

첫 화면에 오늘 날짜를 미리 넣었다. 가운데와 오른쪽은 모두 **04:30**을 선택한 상태다. 개선한 시간표에서는 오전 표시와 삼각형을 따라가면 내가 고른 시각이 어느 칸에서 시작하는지 보인다.

<details>
<summary>앱을 연 날의 날짜 선택 화면 비교하기</summary>

<p align="center">
<img src="figures/prototype/date-old.png" width="37%" alt="날짜 기존 화면">　<img src="figures/prototype/date-new.png" width="37%" alt="날짜 개선 화면">
</p>

</details>

[날짜 선택 장표](study/slides/11.png)　 ·　 [시간표 장표](study/slides/12.png)

### 두 번째 방은 왜 음악연습실이었을까?

빠른 예약으로 B101C를 찾다 보면 B101A 다음에 음악연습실이 나왔다. 같은 종류의 방을 한 번에 훑어볼 수 있도록 B101A부터 B101D까지 이어 붙였다.

![14쪽. 빠른 예약에서 음악연습실과 스터디룸을 용도별로 다시 정렬한 화면](study/slides/14.png)

<details>
<summary><strong>빠른 예약 목록과 실험 시작 화면을 원본 크기로 보기</strong></summary>

<p align="center">
<img src="figures/prototype/quick-old.png" width="37%" alt="기존 목록에서 두 번째로 나오는 음악연습실">　<img src="figures/prototype/quick-new.png" width="37%" alt="개선 목록에서 스터디룸 네 개 뒤로 옮긴 음악연습실">
</p>

<p align="center">
<img src="figures/prototype/home-old.png" width="37%" alt="기존 프로토타입 홈">　<img src="figures/prototype/home-new.png" width="37%" alt="개선 프로토타입 홈">
</p>

</details>

## 빠른 예약은 얼마나 빨랐을까?

[설문 응답자 31명 중 23명](study/slides/40.png)은 빠른 예약이 있다는 걸 몰랐다. 이 기능을 알려 주고 쓰게 하면 시간을 얼마나 아낄 수 있을지도 궁금했다.

고려대 재학생 30명이 기존안과 개선안에서 열람실 좌석 배정, 스터디룸 일반 예약, 빠른 예약을 모두 해 봤다. 앱이 불러오는 속도가 결과에 영향을 덜 주도록 두 버전 모두 Figma로 구현했다.

![재학생 30명의 과제별 평균 수행 시간 차이와 양측 95% 신뢰구간. 마지막 비교만 0을 포함한다.](figures/time-comparison.png)

위의 네 줄은 같은 과제를 두 화면에서 비교한 결과다. 개선안에서는 친구의 잔여 시간을 확인하는 일부터 스터디룸을 빌리는 일까지 모두 빨라졌다. [세 과제의 만족도도 높아졌다.](study/slides/35.png)

**마지막 줄에서 비교 대상이 바뀐다.** 개선안 안에서 일반 예약과 빠른 예약을 비교했다. 일반 예약의 평균 수행 시간이 조금 더 짧았지만, 두 경로의 차이는 통계적으로 유의하지 않았다. [양측 검정 *p* = .189](study/slides/30.png)

과제를 다시 읽어 보면 일반 예약은 **B101B에서 새벽 4시 반부터 3시간**, 빠른 예약은 **B101C에서 아침 7시 반부터 1시간**이었다. 방도 시간대도 달랐다. 다시 실험한다면 같은 방을 같은 시간에 잡도록 하고, 참가자의 절반은 빠른 예약부터 시작하게 하고 싶다.

[실험 과제 원문](study/slides/18.png)　 ·　 [발표 장표와 분석 방법](study/README.md)　 ·　 [그래프 생성 코드](plot_results.py)

<sub>그래프는 팀 발표자료의 평균 차이와 t값으로 양측 95% 신뢰구간을 다시 계산해 그렸다. 원본에 측정 시간의 단위가 없어 발표 수치를 그대로 사용했다.</sub>
