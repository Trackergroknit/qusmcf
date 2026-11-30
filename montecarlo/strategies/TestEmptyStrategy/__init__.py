# free signals: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy


class TestEmptyStrategy(Strategy):
    def should_long(self):
        return False

    def should_short(self):
        return False

    def should_cancel_entry(self):
        return False

    def go_long(self):
        pass

    def go_short(self):
        pass
