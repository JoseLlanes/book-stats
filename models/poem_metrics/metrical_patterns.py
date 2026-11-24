"""Shared behavior for poem metrical-pattern definitions."""

from collections.abc import Mapping, Sequence
from typing import ClassVar, TypedDict

import pandas as pd


class MetricPatternDefinition(TypedDict):
    """Describe the feet that make up a metrical pattern."""

    name: str
    feet: list[list[str]]


class PatternComparison(TypedDict):
    """Tabular fields produced when two stress patterns are compared."""

    metric_name: str
    reference_pattern: str
    compared_pattern: str
    matches: int
    mismatches: int
    score: float
    is_match: bool


class MetricalPattern:
    """Base class for concrete metrical schemas."""

    METRIC_NAME: ClassVar[str]
    METRIC_PATTERN: ClassVar[MetricPatternDefinition]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()

        required_attributes = ("METRIC_NAME", "METRIC_PATTERN")
        missing_attributes = [
            attribute
            for attribute in required_attributes
            if attribute not in cls.__dict__
        ]
        if missing_attributes:
            missing = ", ".join(missing_attributes)
            raise TypeError(f"{cls.__name__} must define: {missing}.")

        metric_name = cls.METRIC_NAME
        if not isinstance(metric_name, str) or not metric_name.strip():
            raise TypeError("METRIC_NAME must be a non-empty string.")

        metric_pattern = cls.METRIC_PATTERN
        if not isinstance(metric_pattern, dict):
            raise TypeError("METRIC_PATTERN must be a dictionary.")

        pattern_name = metric_pattern.get("name")
        feet = metric_pattern.get("feet")
        if not isinstance(pattern_name, str) or not pattern_name.strip():
            raise TypeError("METRIC_PATTERN must contain a non-empty 'name'.")
        if not isinstance(feet, list) or not feet:
            raise TypeError("METRIC_PATTERN must contain a non-empty list of 'feet'.")

        for foot in feet:
            if not isinstance(foot, list) or not foot:
                raise TypeError("Each metrical foot must be a non-empty list.")
            if any(not isinstance(symbol, str) or not symbol for symbol in foot):
                raise TypeError("Each metrical symbol must be a non-empty string.")

    @classmethod
    def expected_pattern(cls) -> list[str]:
        """Return the metric's feet as one flat sequence of symbols."""

        return [symbol for foot in cls.METRIC_PATTERN["feet"] for symbol in foot]

    @classmethod
    def compare_patterns(
        cls,
        reference_pattern: Sequence[str],
        compared_pattern: Sequence[str],
    ) -> PatternComparison:
        """Compare two stress patterns and return match details and a score."""

        reference_symbols = list(reference_pattern)
        compared_symbols = list(compared_pattern)
        if not reference_symbols or not compared_symbols:
            raise ValueError("Both patterns must contain at least one symbol.")

        matching_positions = sum(
            reference_symbol == compared_symbol
            for reference_symbol, compared_symbol in zip(reference_symbols, compared_symbols)
        )
        total_positions = max(len(reference_symbols), len(compared_symbols))
        mismatching_positions = total_positions - matching_positions

        return {
            "metric_name": cls.METRIC_NAME,
            "reference_pattern": " ".join(reference_symbols),
            "compared_pattern": " ".join(compared_symbols),
            "matches": matching_positions,
            "mismatches": mismatching_positions,
            "score": matching_positions / total_positions,
            "is_match": reference_symbols == compared_symbols,
        }

    @classmethod
    def compare_with_metric(
        cls,
        poem_pattern: Sequence[str],
    ) -> PatternComparison:
        """Compare a poem's stress pattern with this metric's expected pattern."""

        return cls.compare_patterns(
            reference_pattern=cls.expected_pattern(),
            compared_pattern=poem_pattern,
        )

    @staticmethod
    def results_to_table(
        results: Sequence[Mapping[str, object]],
    ) -> pd.DataFrame:
        """Convert comparison or analysis results into a pandas table."""

        return pd.DataFrame.from_records(results)
