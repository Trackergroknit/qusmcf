# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy


class TestShortInSpot(Strategy):
    def should_short(self) -> bool:
        return True

    def go_short(self) -> None:
        self.sell = 1, self.price

    def should_long(self):
        return False

    def go_long(self):
        pass

    def should_cancel_entry(self):
        return False


