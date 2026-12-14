# Can a Korean and English news summarizer go to readers?

**Hold the experiment.** A factuality checker passed “Oak orders rose by 12% in March after a price cut.” The announcement never mentioned a price cut. It also rejected a faithful rewrite simply because “orders” was capitalized at the start of a sentence.

| Language | Faithful rewrites flagged | Unsupported additions accepted |
| --- | ---: | ---: |
| English | 7 of 12 | 5 of 6 |
| Korean | 6 of 12 | 5 of 6 |

[Inspect every example](reports/results.md#where-the-checker-breaks) · [Read the release decision](docs/decision.md) · [Product requirements](docs/prd.md)

These 36 written examples vary one fictional announcement per language. They expose two failure modes of matching exact phrases. The rates describe this small challenge set. No live model or human reviewer was evaluated.

## How the launch review works

1. Start with the reader's question. What changed, by how much, and when?
2. Exercise the checks on 48 scripted summaries. The mock generator deliberately introduces seven failures, including a direction reversal and unsolicited advice. The challenge set above tests what that exercise misses.
3. Block critical fact and advice errors. Have two bilingual readers use the [rubric](docs/rubric.md) on new, unseen examples before starting a [reader experiment](docs/experiment.md).

The agreement example flips three labels deliberately. Its kappa of 0.763 illustrates the calculation. A real agreement estimate requires independent reviews.

## Try saved responses offline

Use Python 3.11. No credentials or external model calls are required.

```sh
python -m pip install -r requirements.txt
python run.py
python score_csv.py example.csv
python -m pytest -q
```

Use [example.csv](example.csv) as a template. Supply `locale`, `source` and `output` for each saved response. The optional columns `model`, `latency_ms` and `cost_usd` support separate summaries per model and language. Timing and cost in the example are fictional.

The checker recognizes only the source and language pairs in the [report](reports/results.md). Other pairs receive `manual_review`. Consult the row flags alongside the text. A pass means the rules found no issue. It does not certify accuracy.

[Verification runs](https://github.com/YoungAldehyde/ai-product-case-bilingual-research-assistant/actions)

## 한국어 요약

한영 뉴스 요약 기능을 출시하기 전에 검사기 자체를 점검했습니다. 올바른 의역 24개 중 13개를 잘못 걸렀고 원문에 없는 내용을 더한 12개 중 10개를 통과시켰습니다. 언어별 가상 원문 한 건씩을 변형한 예시입니다. 실제 모델의 출력은 CSV로 불러와 별도로 검사할 수 있습니다.
