"""Context-free grammars and chart parsing with NLTK."""

from collections.abc import Callable

from nltk import CFG, Tree
from nltk.parse import ChartParser
from nltk.parse.api import ParserI
from nltk.tokenize import word_tokenize


def _parse_sentence(parser: ParserI, sentence: str) -> list[Tree]:
    """Map sentence to the list of its parse trees.

    Args:
        parser: an NLTK parser, e.g. ``ChartParser``
        sentence: the sentence to parse

    Returns:
        the parse trees of the sentence
    """
    return list(parser.parse(word_tokenize(sentence)))


def make_parser(
    grammar: CFG, parser: Callable[[CFG], ParserI] = ChartParser
) -> Callable[[str], list[Tree]]:
    """Make a function that maps a sentence to its parse trees under ``grammar``.

    Args:
        grammar: the grammar to parse with
        parser: parser class (or factory) to build from the grammar
    """
    p = parser(grammar)

    def f(sentence: str) -> list[Tree]:
        return _parse_sentence(p, sentence)

    return f


def make_cfg(rules: str) -> CFG:
    """Make a CFG grammar from the given rules.

    Args:
        rules: a string representation of the grammar rules

    Returns:
        the grammar

    >>> make_cfg("S -> 'a'").start()
    S
    """
    return CFG.fromstring(rules)
