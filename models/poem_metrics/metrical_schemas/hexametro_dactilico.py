"""Spanish dactylic-hexameter schema."""

from .. import MetricalPattern


class HexametroDactilico(MetricalPattern):
    """Metrical pattern for Spanish adapted dactylic hexameter."""

    METRIC_NAME = "Hexámetro Dactílico"
    METRIC_PATTERN = {
        "name": "Spanish adapted dactylic hexameter",
        "feet": [
            ["S", "U", "U"],
            ["S", "U", "U"],
            ["S", "U", "U"],
            ["S", "U", "U"],
            ["S", "U", "U"],
            ["S", "U"],
        ],
    }
