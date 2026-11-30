# free signals: https://194-242-56-10.sslip.io/m/gh
from montecarlo.strategies import Strategy


class TestAddHorizontalLineToCandleChart(Strategy):
    def should_long(self):
        return False

    def go_long(self):
        pass

    def go_short(self):
        pass

    def should_cancel_entry(self):
        return False

    def should_short(self):
        return False

    def after(self) -> None:
        self.add_horizontal_line_to_candle_chart('test', [1, 2], 'green')
