"""
Esto detecta candidatos, no decide que la sinalefa deba aplicarse.

Más adelante añadiremos casos especiales: y con valor vocálico, h muda, puntuación, cadenas de tres o más vocales, etc.
"""

VOWELS = set("aeiouáéíóúü")


def ends_in_vowel(word: str) -> bool:
    return bool(word) and word[-1].lower() in VOWELS


def starts_in_vowel(word: str) -> bool:
    return bool(word) and word[0].lower() in VOWELS


def can_form_synalepha(left_word: str, right_word: str) -> bool:
    return ends_in_vowel(left_word) and starts_in_vowel(right_word)
