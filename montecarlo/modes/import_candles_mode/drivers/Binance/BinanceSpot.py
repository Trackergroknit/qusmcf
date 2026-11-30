# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .BinanceMain import BinanceMain
from montecarlo.enums import exchanges


class BinanceSpot(BinanceMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.BINANCE_SPOT,
            rest_endpoint='https://api.binance.com/api',
            backup_exchange_class=None
        )
