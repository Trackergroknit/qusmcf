# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .BybitMain import BybitMain
from montecarlo.enums import exchanges


class BybitSpot(BybitMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.BYBIT_SPOT,
            rest_endpoint='https://api.bybit.com',
            category='spot',
        )
