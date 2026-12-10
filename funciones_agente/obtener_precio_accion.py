
import yfinance as yf
import re
from utils.sanitizar import sanitizar


COMPANY_TICKERS = {
    "microsoft": "MSFT",
    "apple": "AAPL",
    "google": "GOOGL",
    "alphabet": "GOOGL",
    "amazon": "AMZN",
    "meta": "META",
    "facebook": "META",
    "netflix": "NFLX",
    "nvidia": "NVDA",
    "tesla": "TSLA",
    "apple inc": "AAPL",
    "microsoft corp": "MSFT",
    "intel": "INTC",
    "disney": "DIS",
    "spotify": "SPOT",
    "coca cola": "KO",
    "walmart": "WMT"
}


def obtener_precio_accion(driver, user_input):
    """
    Consulta el último precio disponible de una acción.
    """

    company_name = sanitizar(user_input).strip().lower()

    if not company_name:
        return "Por favor, indica el nombre de una empresa."

    if " y " in company_name:
        return "Por favor, consulta una empresa a la vez."

    ticker = COMPANY_TICKERS.get(
        company_name,
        company_name.upper()
    )

    if not re.fullmatch(r"[A-Z0-9.^=-]{1,15}", ticker):
        return "No reconozco esa empresa. Intenta con su símbolo bursátil."

    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")

        if not data.empty:
            price = data["Close"].iloc[-1]

            return (
                f"El último precio disponible de la acción "
                f"de {company_name.title()} ({ticker}) "
                f"es ${price:.2f}."
            )

        return "No se encontraron datos de cotización para esa empresa."

    except Exception:
        return "No fue posible consultar el precio de la acción."
