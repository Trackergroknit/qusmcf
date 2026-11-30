# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
def import_candles(
    exchange: str,
    symbol: str,
    start_date: str,
    show_progressbar: bool = True,
) -> str:
    from montecarlo.modes.import_candles_mode import run

    return run(
        client_id='',
        exchange=exchange,
        symbol=symbol,
        start_date_str=start_date,
        running_via_dashboard=False,
        show_progressbar=show_progressbar
    )
