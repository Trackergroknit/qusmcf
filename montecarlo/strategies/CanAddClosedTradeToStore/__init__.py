# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy
import montecarlo.helpers as jh


class CanAddClosedTradeToStore(Strategy):
    def should_long(self):
        return self.price == 10

    def should_cancel_entry(self):
        return False

    def go_long(self):
        self.buy = 1, self.price
        self.take_profit = 1, 15
