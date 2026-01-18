# from alpaca.data.live import StockDataStream

# API_KEY = "PKU6SFGLRAJGE3IROPQQJ74EDX"
# SECRET_KEY = "14KiCm3NuLuN4X99HF9oTTpGHJmKoarMvoS24QUwxMUu"

# stream = StockDataStream(API_KEY, SECRET_KEY)

# def on_bar(bar):
#     print(bar.symbol, bar.close)

# def start_stream(symbols):
#     for sym in symbols:
#         stream.subscribe_bars(on_bar, sym)

#     stream.run()


from alpaca.data.live import StockDataStream
from alpaca.data.live import CryptoDataStream


API_KEY = "PKU6SFGLRAJGE3IROPQQJ74EDX"
SECRET_KEY = "14KiCm3NuLuN4X99HF9oTTpGHJmKoarMvoS24QUwxMUu"

stream = StockDataStream(API_KEY, SECRET_KEY)

# THIS MUST BE TOP-LEVEL AND ASYNC
async def on_bar(bar):
    from paper_trade import handle_bar
    await handle_bar(bar)

#This is for stocks
# def start_stream(symbols):
#     for sym in symbols:
#         stream.subscribe_bars(on_bar, sym)

#     stream.run()


def start_stream(symbols, on_bar):
    stream = CryptoDataStream(API_KEY, SECRET_KEY)

    for sym in symbols:
        stream.subscribe_bars(on_bar, sym)

    stream.run()

