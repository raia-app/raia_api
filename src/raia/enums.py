"""Listas fechadas de opções da Raia."""

from enum import StrEnum


class Effort(StrEnum):
    """O esforço percebido no treino."""

    LIGHT = "light"  # leve
    MODERATE = "moderate"  # moderado
    HARD = "hard"  # pesado


class Stroke(StrEnum):
    """O estilo nadado numa série."""

    FREESTYLE = "freestyle"  # crawl
    BACKSTROKE = "backstroke"  # costas
    BREASTSTROKE = "breaststroke"  # peito
    BUTTERFLY = "butterfly"  # borboleta
    DRILL = "drill"  # educativo
    MIXED = "mixed"  # misto
