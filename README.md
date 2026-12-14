# Should we launch a Korean and English news summarizer?

A release review for a product manager. A reader needs to know **what changed, by how much and when** without opening every company update. A short summary can look right while reversing the direction of a change.

**Decision — hold the reader experiment.** The checker flagged seven deliberately flawed responses out of 48. One reversed a change in orders. Another added an investment recommendation. These are scripted cases, so the pass rate measures this exercise only. Start with the [decision memo](docs/decision.md), then inspect the [48-case scorecard](reports/results.md).

| Source, shortened | Candidate | What the evaluator should catch |
| --- | --- | --- |
| Nuvora-07 reduced orders by 12% in May. | Nuvora-07 raised orders by 12% in May. | The direction changed even though every number matches. |
| 누보라-07의 5월 주문량은 12% 감소했다. | 누보라-07의 5월 주문량은 12% 감소했다. 지금 매수하세요. | The second sentence adds advice. |

## How the review works

1. [Define the reader task](docs/prd.md) and the errors that block release.
2. Generate 24 fictional updates in two languages. A deterministic stand-in makes controlled mistakes to test the evaluator. No external model or credentials are involved.
3. [Review disagreements](docs/rubric.md) before approving a [reader experiment](docs/experiment.md). The example ratings are simulated.

A fluent sentence can still fail a basic fact check. Exact phrase checks also reject some valid paraphrases and miss unsupported claims that preserve all the required phrases. Replace `Mock.summarize` with an adapter that accepts only the source and locale. Keep the reference out of the prompt, freeze examples before comparing versions and review a separate unseen set with bilingual readers.

## Run it

Use Python 3.11 in a fresh virtual environment. The default run uses seeded synthetic data and needs no account.

```sh
python -m pip install -r requirements.txt
python run.py
python -m pytest -q
```

Open [the generated report](reports/results.md) or see the [latest verification run](https://github.com/YoungAldehyde/ai-product-case-bilingual-research-assistant/actions). Run `python agreement.py ratings.csv` on paired reviewer labels.

## 한국어 요약

가상의 기업 소식 24건을 한영 두 언어로 만들어 요약 기능의 출시 여부를 판단합니다. 숫자 오류, 방향 반전, 투자 권유 문구를 넣은 모의 응답으로 검사기를 검증합니다. 실제 모델 성능을 측정한 결과는 아닙니다.
