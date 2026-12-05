"""Relógios que dizem a data de hoje."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class FixedClock:
    """Um relógio parado: sempre diz a mesma data.

    Serve para os testes, que precisam saber que dia é "hoje"
    sem depender do relógio do computador.
    """

    fixed_date: date

    def today(self):
        """Devolve a data em que este relógio está parado."""
        return self.fixed_date


class SystemClock:
    """O relógio de verdade: pergunta a data ao computador."""

    def today(self):
        """Devolve a data de hoje, segundo o computador."""
        return date.today()
