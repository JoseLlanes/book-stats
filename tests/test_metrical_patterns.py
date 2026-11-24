import pytest

from models.poem_metrics.metrical_patterns import MetricalPattern
from models.poem_metrics.metrical_schemas.hexametro_dactilico import (
    HexametroDactilico,
)


def test_hexameter_schema_inherits_expected_pattern_and_comparison() -> None:
    assert HexametroDactilico.expected_pattern() == [
        "S",
        "U",
        "U",
        "S",
        "U",
        "U",
        "S",
        "U",
        "U",
        "S",
        "U",
        "U",
        "S",
        "U",
        "U",
        "S",
        "U",
    ]

    comparison = HexametroDactilico.compare_with_metric(
        poem_pattern=HexametroDactilico.expected_pattern(),
    )

    assert comparison["metric_name"] == "Hexámetro Dactílico"
    assert comparison["score"] == 1.0
    assert comparison["is_match"] is True


def test_comparison_counts_missing_and_different_symbols() -> None:
    comparison = HexametroDactilico.compare_patterns(
        reference_pattern=["S", "U", "U"],
        compared_pattern=["S", "S"],
    )

    assert comparison["matches"] == 1
    assert comparison["mismatches"] == 2
    assert comparison["score"] == pytest.approx(1 / 3)
    assert comparison["is_match"] is False


def test_results_can_be_returned_as_a_table() -> None:
    comparison = HexametroDactilico.compare_with_metric(
        poem_pattern=HexametroDactilico.expected_pattern(),
    )

    table = HexametroDactilico.results_to_table([comparison])

    assert table.loc[0, "metric_name"] == "Hexámetro Dactílico"
    assert table.loc[0, "score"] == 1.0


def test_subclasses_must_define_both_metric_attributes() -> None:
    with pytest.raises(TypeError, match="METRIC_NAME, METRIC_PATTERN"):
        type("IncompleteMetric", (MetricalPattern,), {})


def test_comparing_empty_patterns_is_rejected() -> None:
    with pytest.raises(ValueError, match="at least one symbol"):
        HexametroDactilico.compare_patterns(
            reference_pattern=[],
            compared_pattern=["S"],
        )
