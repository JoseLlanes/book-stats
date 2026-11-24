"""
La parte importante es que las funciones generan posibilidades. No modifican directamente el verso.


Output:
[
    {
        "boundary": ["La", "estrella"],
        "default": "metrical_hiatus",
        "alternatives": ["synalepha", "metrical_hiatus"]
    },
    {
        "boundary": ["estrella", "ilumina"],
        "default": "metrical_hiatus",
        "alternatives": ["synalepha", "metrical_hiatus"]
    }
]

Genera posibilidades
"""

def detect_synalepha_candidates(words):
    """Find word boundaries that may allow synalepha."""

def generate_synalepha_alternatives(words):
    """Generate synalepha and hiatus alternatives."""

def detect_syneresis_candidates(word_data):
    """Find possible syneresis positions."""

def detect_diaeresis_candidates(word_data):
    """Find possible diaeresis positions."""