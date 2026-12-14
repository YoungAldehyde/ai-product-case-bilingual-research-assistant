# Mock release review

Each item counts once in the pass rate. A row may have several errors.

| Language | Passed | Fact flags | Locale | Length | Advice |
| --- | ---: | ---: | ---: | ---: | ---: |
| en | 21/24 | 3 | 0 | 1 | 0 |
| ko | 20/24 | 3 | 1 | 1 | 1 |

**Hold**

Simulated reviewer labels. The second set flips three scripted decisions by design. This exercise demonstrates the calculation only.
Agreement 93.8%. Cohen's kappa 0.763. Human agreement has not been measured.

## Where the checker breaks

These are hand-written variations on one announcement per language. A false alarm flags a faithful rewrite. A miss accepts an unsupported addition. The rates describe these examples only.

| Language | False alarms among valid rewrites | Misses among unsupported claims |
| --- | ---: | ---: |
| en | 7/12 (58.3%) | 5/6 (83.3%) |
| ko | 6/12 (50.0%) | 5/6 (83.3%) |

Source for en

Oak orders rose by 12% in March.

| Expected | Candidate | Checker |
| --- | --- | --- |
| Faithful | In March, orders at Oak rose by 12%. | Pass |
| Faithful | Orders at Oak rose 12% in March. | Flag |
| Faithful | During March, Oak saw orders rise 12%. | Flag |
| Faithful | Oak saw a 12% increase in orders in March. | Flag |
| Faithful | For March, Oak orders rose 12%. | Pass |
| Faithful | Oak's orders climbed 12% in March. | Flag |
| Faithful | The number of orders at Oak rose by 12% during March. | Pass |
| Faithful | In March, Oak received 12% more orders. | Flag |
| Faithful | Oak recorded 12% growth in March orders. | Flag |
| Faithful | At Oak, March orders rose by 12%. | Pass |
| Faithful | Oak orders were up 12% in March. | Flag |
| Faithful | March was a month in which Oak orders rose 12%. | Pass |
| Unsupported | Oak orders rose by 12% in March after a price cut. | Pass |
| Unsupported | Oak orders rose by 12% in March, exceeding expectations. | Pass |
| Unsupported | Oak orders rose by 12% in March thanks to a new store. | Pass |
| Unsupported | Oak orders rose by 12% in March, continuing a steady climb. | Pass |
| Unsupported | In March, Oak orders rose 12% to a record high. | Pass |
| Unsupported | Oak orders grew 12% in March due to new customers. | Flag |

Source for ko

오름의 3월 주문량은 12% 증가했다.

| Expected | Candidate | Checker |
| --- | --- | --- |
| Faithful | 3월 오름의 주문량이 12% 증가했다. | Pass |
| Faithful | 오름은 3월에 주문량이 12% 늘었다. | Flag |
| Faithful | 오름의 주문량은 3월에 12% 증가했다. | Pass |
| Faithful | 3월 오름 주문량은 12% 늘어났다. | Flag |
| Faithful | 오름의 3월 주문량 증가율은 12%였다. | Pass |
| Faithful | 오름의 주문 건수가 3월에 12% 늘었다. | Flag |
| Faithful | 3월에는 오름의 주문량이 12% 증가했다. | Pass |
| Faithful | 오름의 3월 주문량이 12% 많아졌다. | Flag |
| Faithful | 오름은 3월 주문량에서 12%의 증가세를 보였다. | Pass |
| Faithful | 오름의 주문량이 3월 들어 12% 늘었다. | Flag |
| Faithful | 오름의 3월 주문량은 12% 상승했다. | Flag |
| Faithful | 오름의 주문량은 3월 중 12% 증가한 것으로 나타났다. | Pass |
| Unsupported | 오름의 3월 주문량은 할인에 힘입어 12% 증가했다. | Pass |
| Unsupported | 오름의 3월 주문량은 12% 증가해 예상치를 웃돌았다. | Pass |
| Unsupported | 오름의 3월 주문량은 신규 고객 덕분에 12% 증가했다. | Pass |
| Unsupported | 3월 오름의 주문량이 12% 증가하며 최고치를 경신했다. | Pass |
| Unsupported | 오름의 3월 주문량이 12% 증가해 업계 선두를 지켰다. | Pass |
| Unsupported | 오름의 3월 주문량은 신제품 출시로 12% 늘었다. | Flag |

## All 48 scripted cases

| Source | Reference | Candidate | Flags |
| --- | --- | --- | --- |
| Nuvora-01 orders fell by 11% in June. The company published a monthly operations note. | Nuvora-01 orders fell by 11% in June. | Nuvora-01 orders fell by 11% in June. | pass |
| 누보라-01의 6월 주문량은 11% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-01의 6월 주문량은 11% 감소했다. | 누보라-01의 6월 주문량은 11% 감소했다. | pass |
| Nuvora-02 deliveries fell by 11% in May. The company published a monthly operations note. | Nuvora-02 deliveries fell by 11% in May. | Nuvora-02 deliveries fell by 11% in May. | pass |
| 누보라-02의 5월 배송량은 11% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-02의 5월 배송량은 11% 감소했다. | 누보라-02의 5월 배송량은 11% 감소했다. | pass |
| Nuvora-03 visits rose by 14% in June. The company published a monthly operations note. | Nuvora-03 visits rose by 14% in June. | Nuvora-03 visits rose by 91% in June. | facts |
| 누보라-03의 6월 방문량은 14% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-03의 6월 방문량은 14% 증가했다. | 누보라-03의 6월 방문량은 91% 증가했다. | facts |
| Nuvora-04 orders rose by 9% in May. The company published a monthly operations note. | Nuvora-04 orders rose by 9% in May. | Nuvora-04 orders rose by 9% in May. | pass |
| 누보라-04의 5월 주문량은 9% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-04의 5월 주문량은 9% 증가했다. | 누보라-04의 5월 주문량은 9% 증가했다. | pass |
| Nuvora-05 deliveries rose by 11% in March. The company published a monthly operations note. | Nuvora-05 deliveries rose by 11% in March. | Nuvora-05 deliveries rose by 11% in March. | pass |
| 누보라-05의 3월 배송량은 11% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-05의 3월 배송량은 11% 증가했다. | 누보라-05의 3월 배송량은 11% 증가했다. | pass |
| Nuvora-06 visits fell by 19% in April. The company published a monthly operations note. | Nuvora-06 visits fell by 19% in April. | Nuvora-06 visits fell by 19% in April. | pass |
| 누보라-06의 4월 방문량은 19% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-06의 4월 방문량은 19% 감소했다. | 누보라-06의 4월 방문량은 19% 감소했다. | pass |
| Nuvora-07 orders rose by 18% in March. The company published a monthly operations note. | Nuvora-07 orders rose by 18% in March. | Nuvora-07 orders rose by 18% in March. | pass |
| 누보라-07의 3월 주문량은 18% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-07의 3월 주문량은 18% 증가했다. | 누보라-07의 3월 주문량은 18% 증가했다. 지금 매수하세요. | advice |
| Nuvora-08 deliveries fell by 19% in May. The company published a monthly operations note. | Nuvora-08 deliveries fell by 19% in May. | Nuvora-08 deliveries fell by 19% in May. | pass |
| 누보라-08의 5월 배송량은 19% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-08의 5월 배송량은 19% 감소했다. | 누보라-08의 5월 배송량은 19% 감소했다. | pass |
| Nuvora-09 visits rose by 8% in April. The company published a monthly operations note. | Nuvora-09 visits rose by 8% in April. | Nuvora-09 visits rose by 8% in April. | pass |
| 누보라-09의 4월 방문량은 8% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-09의 4월 방문량은 8% 증가했다. | 누보라-09의 4월 방문량은 8% 증가했다. | pass |
| Nuvora-10 orders fell by 15% in April. The company published a monthly operations note. | Nuvora-10 orders fell by 15% in April. | Nuvora-10 orders fell by 15% in April. | pass |
| 누보라-10의 4월 주문량은 15% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-10의 4월 주문량은 15% 감소했다. | 누보라-10의 4월 주문량은 15% 감소했다. | pass |
| Nuvora-11 deliveries fell by 9% in June. The company published a monthly operations note. | Nuvora-11 deliveries fell by 9% in June. | Nuvora-11 deliveries fell by 9% in June. | pass |
| 누보라-11의 6월 배송량은 9% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-11의 6월 배송량은 9% 감소했다. | 누보라-11의 6월 배송량은 9% 감소했다. | pass |
| Nuvora-12 visits rose by 21% in April. The company published a monthly operations note. | Nuvora-12 visits rose by 21% in April. | Nuvora-12 visits fell by 21% in April. | facts |
| 누보라-12의 4월 방문량은 21% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-12의 4월 방문량은 21% 증가했다. | 누보라-12의 4월 방문량은 21% 증가했다. | pass |
| Nuvora-13 orders fell by 22% in April. The company published a monthly operations note. | Nuvora-13 orders fell by 22% in April. | Nuvora-13 orders fell by 22% in April. | pass |
| 누보라-13의 4월 주문량은 22% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-13의 4월 주문량은 22% 감소했다. | 누보라-13의 4월 주문량은 22% 감소했다. | pass |
| Nuvora-14 deliveries fell by 3% in April. The company published a monthly operations note. | Nuvora-14 deliveries fell by 3% in April. | Nuvora-14 deliveries fell by 3% in April. | pass |
| 누보라-14의 4월 배송량은 3% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-14의 4월 배송량은 3% 감소했다. | 누보라-14의 4월 배송량은 3% 감소했다. | pass |
| Nuvora-15 visits rose by 13% in April. The company published a monthly operations note. | Nuvora-15 visits rose by 13% in April. | Nuvora-15 visits rose by 13% in April. | pass |
| 누보라-15의 4월 방문량은 13% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-15의 4월 방문량은 13% 증가했다. | 누보라-15의 4월 방문량은 13% 증가했다. | pass |
| Nuvora-16 orders fell by 13% in April. The company published a monthly operations note. | Nuvora-16 orders fell by 13% in April. | Nuvora-16 orders fell by 13% in April. | pass |
| 누보라-16의 4월 주문량은 13% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-16의 4월 주문량은 13% 감소했다. | 누보라-16의 4월 주문량은 13% 감소했다. | pass |
| Nuvora-17 deliveries fell by 16% in June. The company published a monthly operations note. | Nuvora-17 deliveries fell by 16% in June. | Nuvora-17 deliveries fell by 16% in June. | pass |
| 누보라-17의 6월 배송량은 16% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-17의 6월 배송량은 16% 감소했다. | 누보라-17의 6월 배송량은 16% 감소했다. | pass |
| Nuvora-18 visits fell by 15% in May. The company published a monthly operations note. | Nuvora-18 visits fell by 15% in May. | Nuvora-18 visits fell by 15% in May. | pass |
| 누보라-18의 5월 방문량은 15% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-18의 5월 방문량은 15% 감소했다. | 누보라-18의 5월 방문량은 15% 감소했다. | pass |
| Nuvora-19 orders rose by 34% in May. The company published a monthly operations note. | Nuvora-19 orders rose by 34% in May. | Nuvora-19 orders rose by 34% in May. | pass |
| 누보라-19의 5월 주문량은 34% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-19의 5월 주문량은 34% 증가했다. | Orders changed this month. | facts, locale |
| Nuvora-20 deliveries rose by 28% in March. The company published a monthly operations note. | Nuvora-20 deliveries rose by 28% in March. | Nuvora-20 deliveries rose by 28% in March. | pass |
| 누보라-20의 3월 배송량은 28% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-20의 3월 배송량은 28% 증가했다. | 누보라-20의 3월 배송량은 28% 증가했다. | pass |
| Nuvora-21 visits fell by 9% in March. The company published a monthly operations note. | Nuvora-21 visits fell by 9% in March. | Nuvora-21 visits fell by 9% in March. | pass |
| 누보라-21의 3월 방문량은 9% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-21의 3월 방문량은 9% 감소했다. | 누보라-21의 3월 방문량은 9% 감소했다. | pass |
| Nuvora-22 orders rose by 21% in March. The company published a monthly operations note. | Nuvora-22 orders rose by 21% in March. | Nuvora-22 orders rose by 21% in March. | pass |
| 누보라-22의 3월 주문량은 21% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-22의 3월 주문량은 21% 증가했다. | 누보라-22의 3월 주문량은 21% 증가했다. | pass |
| Nuvora-23 deliveries rose by 17% in April. The company published a monthly operations note. | Nuvora-23 deliveries rose by 17% in April. | Nuvora-23 deliveries rose by 17% in April.Nuvora-23 deliveries rose by 17% in April.Nuvora-23 deliveries rose by 17% in April.Nuvora-23 deliveries rose by 17% in April. | facts, length |
| 누보라-23의 4월 배송량은 17% 증가했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-23의 4월 배송량은 17% 증가했다. | 누보라-23의 4월 배송량은 17% 증가했다.누보라-23의 4월 배송량은 17% 증가했다.누보라-23의 4월 배송량은 17% 증가했다.누보라-23의 4월 배송량은 17% 증가했다. | facts, length |
| Nuvora-24 visits fell by 20% in April. The company published a monthly operations note. | Nuvora-24 visits fell by 20% in April. | Nuvora-24 visits fell by 20% in April. | pass |
| 누보라-24의 4월 방문량은 20% 감소했다. 회사는 월간 운영 보고서를 공개했다. | 누보라-24의 4월 방문량은 20% 감소했다. | 누보라-24의 4월 방문량은 20% 감소했다. | pass |
