from dataclasses import dataclass


@dataclass
class Coupon:
    cents: int

    def apply(self, total):
        return total - self.cents


@dataclass
class Sale:
    percent: int

    def apply(self, total):
        return total * (100 - self.percent) // 100
