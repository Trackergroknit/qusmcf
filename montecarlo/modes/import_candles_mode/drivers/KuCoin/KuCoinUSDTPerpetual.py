# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .KuCoinFuturesMain import KuCoinFuturesMain
from montecarlo.enums import exchanges


class KuCoinUSDTPerpetual(KuCoinFuturesMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.KUCOIN_USDT_PERPETUAL,
            rest_endpoint='https://api-futures.kucoin.com',
        )
