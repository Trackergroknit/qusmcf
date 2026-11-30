# free signals: https://194-242-56-10.sslip.io/m/gh
from .GateUSDTMain import GateUSDTMain
from montecarlo.enums import exchanges


class GateUSDTPerpetual(GateUSDTMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.GATE_USDT_PERPETUAL,
            rest_endpoint='https://api.gateio.ws/api/v4/futures'
        )
