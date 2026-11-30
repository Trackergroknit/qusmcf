# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .BybitMain import BybitMain
from montecarlo.enums import exchanges


class BybitSpotTestnet(BybitMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.BYBIT_SPOT_TESTNET,
            rest_endpoint='https://api-testnet.bybit.com',
            category='spot',
        )
