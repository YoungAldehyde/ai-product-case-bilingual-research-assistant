import pytest
from run import Mock, cases, checks, evaluate
from agreement import agreement


def test_pairs_and_clean_references():
    examples = list(cases())
    assert len({c.source for c in examples}) == 48
    assert all(all(checks(c, c.reference).values()) for c in examples)


def test_failure_paths():
    failures = [set(row[2]) for row in evaluate(Mock())]
    assert failures.count(set()) == 41
    assert {"advice"} in failures and {"facts"} in failures
    assert any("length" in f for f in failures)
    assert any("locale" in f for f in failures)


def test_unsupported_number():
    c = next(cases())
    assert not checks(c, c.reference + " 2.5%")["facts"]


def test_kappa():
    assert agreement([1, 0], [0, 1]) == (0, -1)
    assert agreement([1], [1]) == (1, None)
    with pytest.raises(ValueError):
        agreement([1], [])
