# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from .BybitMain import BybitMain
from montecarlo.enums import exchanges


class BybitUSDCPerpetual(BybitMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.BYBIT_USDC_PERPETUAL,
            rest_endpoint='https://api.bybit.com',
            category='linear',
        )
