from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Line:
    unit_cents: int
    count: int

    def total(self):
        if self.unit_cents < 0 or self.count < 1:
            raise ValueError()
        return self.unit_cents * self.count


class Adjustment(Protocol):
    def apply(self, subtotal: int) -> int: ...


def checkout(lines, rules):
    amount = sum(line.total() for line in lines)
    for rule in rules:
        amount = rule.apply(amount)
    return max(0, amount)
