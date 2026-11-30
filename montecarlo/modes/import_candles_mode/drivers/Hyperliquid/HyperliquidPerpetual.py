# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from .HyperliquidPerpetualMain import HyperliquidPerpetualMain
from montecarlo.enums import exchanges


class HyperliquidPerpetual(HyperliquidPerpetualMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.HYPERLIQUID_PERPETUAL,
            rest_endpoint='https://api.hyperliquid.xyz/info'
        )
