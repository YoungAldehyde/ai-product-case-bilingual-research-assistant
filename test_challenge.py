from io import StringIO
import pytest
from challenge import CHALLENGE
from run import challenge_report
from score_csv import score


def test_reference_and_challenge():
    for lang, (source, _, valid, unsupported) in CHALLENGE.items():
        assert len(set(valid + unsupported)) == 18 and len(valid) == 12
        csv = f"source,locale,output\n{source},{lang},{source}\n"
        assert score(StringIO(csv))["items"][0]["flags"] == []
    assert sum(line.startswith("| Faithful |") for line in challenge_report()) == 24


def test_unknown_and_optional_metadata():
    data = "source,locale,output,model,latency_ms,cost_usd\nunknown,en,x,one,,\nunknown,en,y,one,123,0.003\n"
    result = score(StringIO(data))["summary"][0]
    assert result["passed"] == 0 and result["manual_review"] == 2
    assert result["mean_latency_ms"] == 123 and result["measured_times"] == 1
    assert result["reported_cost_usd"] == 0.003


@pytest.mark.parametrize(
    "data", ["source,locale\nx,en\n", "source,locale,output,cost_usd\nx,en,y,nan\n"]
)
def test_invalid_csv(data):
    with pytest.raises(ValueError):
        score(StringIO(data))
