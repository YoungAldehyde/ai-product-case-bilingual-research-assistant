# Mock release review

Each item counts once in the pass rate. A row may have several errors.

| Language | Passed | Fact flags | Locale | Length | Advice |
| --- | ---: | ---: | ---: | ---: | ---: |
| en | 21/24 | 3 | 0 | 1 | 0 |
| ko | 20/24 | 3 | 1 | 1 | 1 |

**Hold**

Synthetic reviewer exercise. Each reviewer assigned a binary pass or fail label.
Agreement 93.8%. Cohen’s kappa 0.763.

## All test cases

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
