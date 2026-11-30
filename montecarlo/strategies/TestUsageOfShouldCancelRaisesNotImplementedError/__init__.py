# free signals: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy
import montecarlo.helpers as jh
from montecarlo import utils


class TestUsageOfShouldCancelRaisesNotImplementedError(Strategy):
    def should_long(self) -> bool:
        return self.price == 10

    def go_long(self) -> None:
        self.buy = 1, self.price - 5

    def should_cancel(self) -> bool:
        return False
