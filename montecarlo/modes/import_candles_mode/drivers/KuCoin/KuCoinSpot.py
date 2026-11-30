# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from .KuCoinSpotMain import KuCoinSpotMain
from montecarlo.enums import exchanges


class KuCoinSpot(KuCoinSpotMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.KUCOIN_SPOT,
            rest_endpoint='https://api.kucoin.com',
        )
