from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

API_KEY = "PKU6SFGLRAJGE3IROPQQJ74EDX"
SECRET_KEY = "14KiCm3NuLuN4X99HF9oTTpGHJmKoarMvoS24QUwxMUu"

client = TradingClient(API_KEY, SECRET_KEY, paper=True)

def place_order(symbol, qty, side):
    order = MarketOrderRequest(
        symbol=symbol,
        qty=qty,
        side=OrderSide.BUY if side == "buy" else OrderSide.SELL,
        time_in_force=TimeInForce.GTC
    )

    client.submit_order(order)
