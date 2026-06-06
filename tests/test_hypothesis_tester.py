import numpy as np
import pytest

from graph_hypothesis.hypothesis_tester import hypothesis_tester


def test_invalid_test_type_raises():
    with pytest.raises(AssertionError):
        hypothesis_tester(1.0, [0.0, 1.0, 2.0], "not-a-test")


def test_greater_add_one_estimator():
    # 100 permutation values 0..99, observed = 100 (strictly greater than all).
    perms = [float(i) for i in range(100)]
    p = hypothesis_tester(100.0, perms, "greater")
    # extreme_count = 0 -> (0 + 1) / (100 + 1)
    assert p == pytest.approx(1 / 101)


def test_less_add_one_estimator():
    perms = [float(i) for i in range(100)]
    p = hypothesis_tester(-1.0, perms, "less")
    assert p == pytest.approx(1 / 101)


def test_two_sided_is_double_the_smaller_tail():
    # Symmetric-ish null; observed sits at the extreme high end.
    perms = [float(i) for i in range(100)]
    observed = 100.0
    p_two = hypothesis_tester(observed, perms, "two-sided")

    n = len(perms)
    p_greater = (np.sum(np.array(perms) >= observed) + 1) / (n + 1)
    p_less = (np.sum(np.array(perms) <= observed) + 1) / (n + 1)
    expected = min(1.0, 2.0 * min(p_greater, p_less))
    assert p_two == pytest.approx(expected)


def test_two_sided_never_exceeds_one():
    # Observed equal to the median of a symmetric null -> both tails large,
    # doubling must be capped at 1.0.
    perms = [float(i) for i in range(101)]
    p = hypothesis_tester(50.0, perms, "two-sided")
    assert p <= 1.0


def test_nans_are_filtered():
    perms = [1.0, 2.0, np.nan, 3.0]
    # Should not raise and should ignore the nan.
    p = hypothesis_tester(2.0, perms, "greater")
    assert not np.isnan(p)


def test_all_nan_returns_nan():
    perms = [np.nan, np.nan]
    p = hypothesis_tester(1.0, perms, "greater")
    assert np.isnan(p)
