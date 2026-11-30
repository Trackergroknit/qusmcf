# free signals: https://194-242-56-10.sslip.io/m/gh
from .KrakenPerpetualMain import KrakenPerpetualMain
from montecarlo.enums import exchanges


class KrakenPerpetual(KrakenPerpetualMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.KRAKEN_PERPETUAL,
            rest_endpoint='https://futures.kraken.com',
        )
