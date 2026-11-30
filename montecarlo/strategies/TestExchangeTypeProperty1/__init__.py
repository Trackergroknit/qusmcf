# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy


class TestExchangeTypeProperty1(Strategy):
    def before(self) -> None:
        if self.index == 0:
            assert self.exchange_type == "spot"

    def should_long(self):
        return False

    def go_long(self):
        pass

    def should_cancel_entry(self):
        return False
