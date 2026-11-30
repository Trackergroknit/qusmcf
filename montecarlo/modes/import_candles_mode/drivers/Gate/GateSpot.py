# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .GateSpotMain import GateSpotMain
from montecarlo.enums import exchanges


class GateSpot(GateSpotMain):
    def __init__(self) -> None:
        super().__init__(
            name=exchanges.GATE_SPOT,
            rest_endpoint='https://api.gateio.ws/api/v4/spot'
        )
