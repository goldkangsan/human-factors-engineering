# KLIB2 좌석 배정 및 스터디룸 예약 UI 사용성 평가

**[기존안과 개선안 비교하기](https://goldkangsan.github.io/demos/library/index.html)** · [실험 결과](#실험-결과) · [Figma 화면 7쌍](#기존안과-개선안) · [발표 장표 29장](study/README.md) · [오프라인 비교 파일](study/KLIB2.zip?raw=true)

**B86번 맞은편은 몇 번 좌석일까?** 기존안은 좌석을 격자로 나타냈다. 개선안에서는 좌석을 실제 책상 배치에 맞춰 놓고 출입구와 창문을 표시했다.

<p align="center">
  <a href="https://goldkangsan.github.io/demos/library/index.html"><img src="figures/cover.png" alt="기존 Figma 좌석 격자와 실제 책상 배치를 반영한 개선안" width="100%"></a>
</p>

비교 페이지에서 **배치도 → 잔여 시간 → 좌석 선택**을 눌러 두 화면을 같은 단계에서 비교할 수 있다.

**실험**　고려대학교 재학생 30명이 기존안과 개선안에서 열람실 좌석 배정, 스터디룸 일반 예약, 빠른 예약을 각각 수행했다.

**결과**　개선안에서 세 과제 모두 수행시간이 단축되고 만족도가 높아졌다(각 *p* < .001). 좌석 배정 중 오류 횟수도 감소했다(*p* < .001). 개선안 내 일반 예약과 빠른 예약의 수행시간 차이는 유의하지 않았다(*p* = .189).

## 연구 설계

<kbd>Figma</kbd> <kbd>Python</kbd> <kbd>Wilcoxon signed-rank test</kbd>

**2024년 3월–6월** 고려대학교 인간공학 팀 프로젝트<br>
**금강산** 사용자 조사 · 예약 과정 분석 · Figma 프로토타입 디자인

[사전 조사](study/slides/04.png) · [측정 지표](study/slides/15.png) · [검정 방법](study/README.md)

| 구분 | 내용 |
| --- | --- |
| 사전 조사 | 심층 인터뷰와 설문(응답자 31명)으로 주요 이용 기능과 사용상의 어려움 파악 |
| 실험 설계 | 고려대학교 재학생 30명이 기존안과 개선안을 모두 사용. 로딩 속도 차이를 줄이기 위해 두 조건 모두 Figma로 구현 |
| 측정 지표 | 수행시간 4개 구간, 과제별 만족도(7점 척도), 좌석 배정 과제의 오류 횟수 |
| 통계 분석 | 수행시간은 대응표본 *t* 검정, 만족도와 오류 횟수는 Wilcoxon 부호순위 검정. 유의수준 .05 |

### 실험 과제

| 과제 | 수행 조건 | 시간 측정 |
| --- | --- | --- |
| [열람실 좌석 배정](study/slides/17.png) | 하나스퀘어 B86번 좌석의 잔여 시간 확인 후 맞은편 좌석을 3시간 배정 | 잔여 시간 확인과 좌석 배정을 분리해 측정 |
| [스터디룸 일반 예약](study/slides/18.png) | 5월 13일 B101B, 04:30–07:30, 용도 ‘스터디’ | 예약 완료 후 홈 복귀까지 |
| [스터디룸 빠른 예약](study/slides/18.png) | 5월 13일 B101C, 07:30–08:30, 용도 ‘스터디’ | 예약 완료 후 홈 복귀까지 |

두 스터디룸 과제 모두 참가자 정보 입력을 생략했다.

## 실험 결과

### 기존안과 개선안의 수행시간 차이

같은 참가자의 기존안 수행시간에서 개선안 수행시간을 뺀 뒤, 30명의 차이를 평균했다. **네 구간 모두 개선안의 평균 수행시간이 짧았다**(단측 대응표본 *t* 검정, 각 *p* < .001).

![그림 1. 네 측정 구간의 기존안과 개선안 간 평균 차이 및 개선안 내 예약 경로 간 평균 차이. 점은 평균 차이, 가로선은 양측 95% 신뢰구간이다.](figures/time-comparison.png)

<sub>그림 1. 팀 발표자료의 평균 차이와 t값으로 양측 95% 신뢰구간을 재구성했다. 발표자료에 시간 단위가 명시되지 않아 발표 수치를 그대로 표시했다. [계산 방법](study/README.md#신뢰구간-재구성) · [그래프 코드](plot_results.py)</sub>

### 만족도 및 좌석 배정 오류

| 지표 | 기존안 → 개선안 | 검정 통계량 | 원본 |
| --- | --- | ---: | --- |
| 열람실 좌석 배정 만족도 | 상승 | *V* = 0 | [24쪽](study/slides/24.png) |
| 스터디룸 일반 예약 만족도 | 상승 | *V* = 0 | [27쪽](study/slides/27.png) |
| 스터디룸 빠른 예약 만족도 | 상승 | *V* = 0 | [29쪽](study/slides/29.png) |
| 좌석 배정 중 오류 횟수 | 감소 | *V* = 351 | [25쪽](study/slides/25.png) |

네 지표의 변화는 모두 통계적으로 유의했다(단측 Wilcoxon 부호순위 검정, 각 *p* < .001).

### 개선안 내 일반 예약과 빠른 예약 비교

일반 예약에서 빠른 예약을 뺀 평균 수행시간 차이는 **−0.97**이었다. 양측 95% 신뢰구간은 [−2.44, 0.50]으로 0을 포함했다. 두 경로의 수행시간 차이는 통계적으로 유의하지 않았다([양측 대응표본 *t*(29) = −1.35, *p* = .189](study/slides/30.png)).

## 기존안과 개선안

### 열람실 좌석의 위치와 선택 상태 표시

[설문 응답자 31명 중 13명(41.9%)](study/slides/39.png)이 가장 불편한 점으로 실제 좌석 위치 파악을 꼽았다. 개선안은 실제 책상 배치에 맞춰 좌석을 배열하고, 입구·기둥·창문을 기준점으로 표시했다.

기존안에서는 B86번의 이용 종료 시각을 표시하는 팝업이 인접 좌석을 가렸다. 개선안에서는 종료 시각을 책상 영역 밖에 표시하고, 이용 시간을 설정하는 동안 선택한 좌석에 강조색을 유지했다.

<p align="center">
<img src="figures/prototype/seat-lookup.png" width="31%" alt="기존안의 잔여 시간 안내창과 인접 좌석의 겹침">　<img src="figures/prototype/seat-left.png" width="31%" alt="개선안에서 좌석 배치도 아래에 표시한 종료 시각">　<img src="figures/prototype/seat-choice-new.png" width="31%" alt="이용 시간 설정 중 선택한 좌석의 강조 표시">
</p>

<details>
<summary>좌석 배치도와 선택 상태의 기존안·개선안 원본</summary>

**좌석 배치도**　[설계 근거 9쪽](study/slides/09.png)

<p align="center">
<img src="figures/prototype/seat-grid.png" width="37%" alt="기존 좌석 배치도">　<img src="figures/prototype/seat-layout.png" width="37%" alt="개선 좌석 배치도">
</p>

**이용 시간 설정 중 선택 상태**　[설계 근거 10쪽](study/slides/10.png)

<p align="center">
<img src="figures/prototype/seat-choice-old.png" width="37%" alt="기존 좌석 선택 화면">　<img src="figures/prototype/seat-choice-new.png" width="37%" alt="선택한 좌석을 강조한 개선 화면">
</p>

</details>

### 스터디룸 예약 날짜 및 시간 선택

[기존 예약 절차](study/slides/08.png)는 날짜 선택부터 예약 완료까지 9단계였다. 개선안은 당일 날짜를 기본값으로 설정하고, 선택한 시작 시각을 시간표와 입력란에 함께 표시했다. 아래는 04:30을 선택한 두 화면이다.

<p align="center">
<img src="figures/time-before.png" width="37%" alt="기존안의 시작 시각 입력란">　<img src="figures/time-after.png" width="37%" alt="개선안의 오전·오후 표시와 선택 시각 표식">
</p>

<details>
<summary>날짜 기본값과 시작 시각 표시의 설계 근거</summary>

![11쪽. 예약 날짜 기본값 변경](study/slides/11.png)
![12쪽. 오전·오후 구분과 시작 시각 표시](study/slides/12.png)

<p align="center">
<img src="figures/prototype/date-old.png" width="37%" alt="기존 날짜 선택 화면">　<img src="figures/prototype/date-new.png" width="37%" alt="당일 날짜가 기본으로 입력된 개선안">
</p>

</details>

### 빠른 예약의 시설 목록

[설문 응답자 31명 중 23명(74.2%)](study/slides/40.png)이 빠른 예약 기능을 알지 못했다. 개선안에서는 시설 목록을 용도별로 정렬해 스터디룸을 연속해서 비교할 수 있도록 했다.

![그림 2. 빠른 예약의 시설 목록 정렬 전후 비교](study/slides/14.png)

<details>
<summary>빠른 예약 목록과 홈 화면의 기존안·개선안 원본</summary>

<p align="center">
<img src="figures/prototype/quick-old.png" width="37%" alt="기존안의 시설 목록">　<img src="figures/prototype/quick-new.png" width="37%" alt="개선안에서 용도별로 정렬한 시설 목록">
</p>

<p align="center">
<img src="figures/prototype/home-old.png" width="37%" alt="기존안의 홈 화면">　<img src="figures/prototype/home-new.png" width="37%" alt="개선안의 홈 화면">
</p>

</details>

## 해석 및 한계

- **개별 설계 요소의 효과**　배치도, 선택 표시, 기본값 등 여러 요소를 동시에 바꿨다. 개별 설계 요소가 수행시간 단축에 기여한 정도는 분리해 추정하기 어렵다.
- **예약 경로 간 비교**　일반 예약과 빠른 예약은 대상 공간, 시작 시각, 이용 시간이 달랐다. 경로 자체의 효과를 추정하려면 예약 조건을 통일하고 수행 순서를 교차 배정해야 한다.
- **실제 사용 환경**　재학생 30명이 Figma에서 지정 과제를 수행했다. 실제 서비스의 로딩 시간이나 장기간 사용 후의 변화는 별도 검증이 필요하다.

[과제 및 검정 원문](study/README.md)　 ·　 [화면 7쌍 내려받기](study/KLIB2.zip?raw=true)　 ·　 [결과 그래프 재현](plot_results.py)

<sub>화면 비교 파일은 ZIP을 풀고 `KLIB2.html`을 브라우저에서 열면 된다.</sub>
