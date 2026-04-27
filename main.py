import asyncio
import datetime
import io
import json
import random
import urllib.parse

import pandas as pd
import pytz
import requests
import ta
from websocket import create_connection

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = "6800941891:AAHTd7mQjz85AoPS0BR7PaYa2uJ7XLUrS4s"
TELEGRAM_BOT_TOKEN_10K = "7392244699:AAGJ98GHMSuHg4f2O6f8-Fqej3edz6lMM3s"

# Telegram Chat IDs
MAIN_CHAT_ID = "-1002633941454"
BACKUP_CHAT_ID = "-1002517578714"
VIP_CHAT_ID = "-1002340541854"
PERSONAL_CHAT_ID = "512976974"

# Analiz edilmeyecek coinler
EXCLUDED_COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "AVAXUSDT", "BNBUSDT", "XRPUSDT"]
BINANCE_FUTURES_BASE_URL = "https://fapi.binance.com"


def sayi_formatla(sayi):
    """Sayilari K, M, B formatinda gosterir."""
    birimler = [
        (1_000_000_000, "K"),
        (1_000_000, "M"),
        (1_000, "B"),
    ]

    for sinir, birim in birimler:
        if sayi >= sinir:
            bolum = sayi / sinir
            if bolum.is_integer():
                return f"{bolum:.0f}{birim}"
            return f"{bolum:.1f}{birim}"
    return f"{sayi:.1f}"


def create_inline_keyboard(coin):
    """Coin icin inline keyboard olusturur."""
    keyboard = {
        "inline_keyboard": [
            [
                {
                    "text": "📊 TradingView",
                    "url": f"https://tr.tradingview.com/chart/?symbol=BINANCE%3A{coin}.P",
                }
            ]
        ]
    }
    return json.dumps(keyboard)


def send_msg_with_buttons(text, chat_id, coin, token=TELEGRAM_BOT_TOKEN):
    """Telegram mesaj gonderme fonksiyonu - inline butonlar ile."""
    try:
        url = f"https://api.telegram.org/bot{token}/sendMessage"

        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "HTML",
            "reply_markup": create_inline_keyboard(coin),
        }

        response = requests.post(url, json=payload, timeout=10)

        if response.status_code == 200:
            print(f"✅ Mesaj gonderildi (butonlarla): {chat_id}")
        else:
            print(f"❌ Mesaj gonderilemedi: {response.status_code}")
            print(f"Response: {response.text}")

    except Exception as e:
        print(f"❌ Telegram mesaj hatasi: {e}")


def send_msg(text, chat_id, token=TELEGRAM_BOT_TOKEN):
    """Telegram mesaj gonderme fonksiyonu - buton olmadan."""
    try:
        encoded_text = urllib.parse.quote(text)

        url_req = (
            f"https://api.telegram.org/bot{token}/sendMessage?"
            f"chat_id={chat_id}&text={encoded_text}&parse_mode=HTML"
        )
        response = requests.get(url_req, timeout=10)

        if response.status_code == 200:
            print(f"✅ Mesaj gonderildi: {chat_id}")
        else:
            print(f"❌ Mesaj gonderilemedi: {response.status_code}")

    except Exception as e:
        print(f"❌ Telegram mesaj hatasi: {e}")


def send_msg_10k(text, chat_id):
    """10K+ islemler icin ozel bot token'i ile mesaj gonderme."""
    send_msg(text, chat_id, TELEGRAM_BOT_TOKEN_10K)


def send_photo_with_buttons(chat_id, image_data, caption, coin, token=TELEGRAM_BOT_TOKEN):
    """Telegram'a fotograf gonderme fonksiyonu - inline butonlar ile."""
    try:
        url = f"https://api.telegram.org/bot{token}/sendPhoto"

        if isinstance(image_data, bytes):
            photo_file = io.BytesIO(image_data)
            photo_file.name = "chart.png"
        else:
            photo_file = image_data

        files = {"photo": photo_file}
        data = {
            "chat_id": chat_id,
            "caption": caption,
            "parse_mode": "HTML",
            "reply_markup": create_inline_keyboard(coin),
        }

        response = requests.post(url, files=files, data=data, timeout=30)

        if response.status_code == 200:
            print(f"✅ Grafik gonderildi (butonlarla): {chat_id}")
            return response
        print(f"❌ Grafik gonderilemedi: {response.status_code}")
        print(f"Response: {response.text}")
        return None

    except Exception as e:
        print(f"❌ Telegram fotograf hatasi: {e}")
        return None


def send_photo(chat_id, image_data, caption, token=TELEGRAM_BOT_TOKEN):
    """Telegram'a fotograf gonderme fonksiyonu - buton olmadan."""
    try:
        url = f"https://api.telegram.org/bot{token}/sendPhoto"

        if isinstance(image_data, bytes):
            photo_file = io.BytesIO(image_data)
            photo_file.name = "chart.png"
        else:
            photo_file = image_data

        files = {"photo": photo_file}
        data = {
            "chat_id": chat_id,
            "caption": caption,
            "parse_mode": "HTML",
        }

        response = requests.post(url, files=files, data=data, timeout=30)

        if response.status_code == 200:
            print(f"✅ Grafik gonderildi: {chat_id}")
            return response
        print(f"❌ Grafik gonderilemedi: {response.status_code}")
        print(f"Response: {response.text}")
        return None

    except Exception as e:
        print(f"❌ Telegram fotograf hatasi: {e}")
        return None


def tw_chart(coin):
    """TradingView tarzi grafik olusturma."""
    try:
        keys = [
            "Wp60Tm9F2W6znztPJB0dn2QhcXRpUBqn5VwmjkG9",
            "1WfDAYqTus5xcs3EoYyAN844cBxg9YYC54Vt4gkk",
            "BiHZsOPKZfaUuTj6csDH643R2GKdKPHy8jY4Ti0X",
            "qgiugtuOhGayOM43nkkko6uGOpZQcNil6kbfXw8s",
            "zxZNmLsZ8E18PAdNe9dDF9jJc80EXcG5ar7GTdky",
        ]

        url = "https://api.chart-img.com/v2/tradingview/layout-chart/oSLLUutY/"
        headers = {
            "x-api-key": keys[random.randint(0, len(keys) - 1)],
            "content-type": "application/json",
        }
        data = {
            "height": 600,
            "width": 800,
            "theme": "light",
            "interval": "1h",
            "symbol": f"BINANCE:{coin}.P",
        }

        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=15)

        if response.status_code == 200:
            return response.content
        print(f"❌ Grafik API hatasi: {response.status_code}")
        return None

    except Exception as e:
        print(f"❌ Grafik olusturma hatasi: {e}")
        return None


def get_active_binance_symbols():
    """Binance'den aktif USDT perpetual futures ciftlerini ceker."""
    try:
        url = "https://fapi.binance.com/fapi/v1/exchangeInfo"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        active_symbols = []

        for symbol_info in data["symbols"]:
            symbol = symbol_info["symbol"]
            status = symbol_info["status"]

            if (
                symbol.endswith("USDT")
                and status == "TRADING"
                and symbol_info["contractType"] == "PERPETUAL"
                and symbol not in EXCLUDED_COINS
            ):
                active_symbols.append(symbol)

        print(f"✅ {len(active_symbols)} aktif USDT perpetual futures cifti bulundu")
        print(f"🚫 Excluded coinler: {', '.join([coin.replace('USDT', '') for coin in EXCLUDED_COINS])}")
        return sorted(active_symbols)

    except Exception as e:
        print(f"❌ Binance API hatasi: {e}")
        return get_fallback_symbols()


def get_binance_klines(symbol, interval="1h", limit=24):
    """Binance futures klines verisini DataFrame olarak dondurur."""
    url = f"{BINANCE_FUTURES_BASE_URL}/fapi/v1/klines"
    response = requests.get(
        url,
        params={"symbol": symbol, "interval": interval, "limit": limit},
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(
        data,
        columns=[
            "open_time",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "close_time",
            "quote_asset_volume",
            "number_of_trades",
            "taker_buy_base_asset_volume",
            "taker_buy_quote_asset_volume",
            "ignore",
        ],
    )

    for col in ["open", "high", "low", "close", "volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")
    return df


def get_fallback_symbols():
    """API hatasi durumunda kullanilacak temel coin listesi."""
    all_symbols = [
        "BTCUSDT",
        "ETHUSDT",
        "BNBUSDT",
        "ADAUSDT",
        "SOLUSDT",
        "XRPUSDT",
        "DOGEUSDT",
        "AVAXUSDT",
        "DOTUSDT",
        "LINKUSDT",
        "MATICUSDT",
        "UNIUSDT",
        "LTCUSDT",
        "BCHUSDT",
        "ATOMUSDT",
        "FILUSDT",
        "ICPUSDT",
        "ETCUSDT",
        "XLMUSDT",
        "VETUSDT",
        "TRXUSDT",
        "NEARUSDT",
        "AAVEUSDT",
        "INJUSDT",
        "APTUSDT",
    ]
    return [symbol for symbol in all_symbols if symbol not in EXCLUDED_COINS]


def initialize_coin_data(symbols):
    """Coin dictionary'lerini initialize eder."""
    current_time = datetime.datetime.utcnow()

    coin_dict = {}
    coin_count = {}
    coin_res = {}
    coin_dict2 = {}
    coin_count2 = {}

    for symbol in symbols:
        coin_dict[symbol] = current_time
        coin_count[symbol] = 0
        coin_res[symbol] = 0
        coin_dict2[symbol] = current_time
        coin_count2[symbol] = 0

    return coin_dict, coin_count, coin_res, coin_dict2, coin_count2


def initialize_bot_data():
    """Bot baslangicinda coin verilerini hazirlar."""
    print("🚀 Bot baslatiliyor...")

    try:
        active_symbols = get_active_binance_symbols()
        return initialize_coin_data(active_symbols)
    except Exception as e:
        print(f"❌ Initialize hatasi: {e}")
        fallback_symbols = get_fallback_symbols()
        return initialize_coin_data(fallback_symbols)


websocket_uri = "wss://fstream.binance.com/market/ws/!forceOrder@arr"

# Global variables
coin_dict, coin_count, coin_res, coin_dict2, coin_count2 = initialize_bot_data()


async def binance_liquidations(uri):
    """Ana likvidasyon takip fonksiyonu."""
    global coin_dict, coin_count, coin_res, coin_dict2, coin_count2

    print(f"🔗 Websocket baglaniyor: {uri}")

    ws = create_connection(uri)
    try:
        while True:
            msg = ws.recv()
            msg = json.loads(msg)

            direction = msg["o"]["S"]
            coin = msg["o"]["s"]
            quantity = float(msg["o"]["q"])
            price = float(msg["o"]["p"])

            if coin not in coin_dict:
                now = datetime.datetime.utcnow()
                coin_dict[coin] = now
                coin_count[coin] = 0
                coin_res[coin] = 0
                coin_dict2[coin] = now
                coin_count2[coin] = 0

            try:
                now = datetime.datetime.utcnow()

                difference = now - coin_dict[coin]
                hour_diff = difference.total_seconds() / 3600

                if now.hour == 0 and hour_diff > 2:
                    coin_dict[coin] = now
                    coin_count[coin] = 0
                    coin_res[coin] = 0

                istanbul_tz = pytz.timezone("Europe/Istanbul")
                istanbul_now = datetime.datetime.now(istanbul_tz)

                start_time = istanbul_now.replace(hour=16, minute=0, second=0, microsecond=0)
                end_time = istanbul_now.replace(hour=18, minute=0, second=0, microsecond=0)

                if 1:  # not (start_time <= istanbul_now <= end_time):
                    if quantity * price > 100 and direction == "BUY" and coin not in EXCLUDED_COINS:
                        try:
                            df1h = get_binance_klines(coin, interval="1h", limit=24)

                            volume_24h = sum(df1h["volume"])

                            if 1:  # coin_count[coin] < 40:
                                istanbul_time = istanbul_now.strftime("%H:%M")

                                if coin_count[coin] == 0:
                                    coin_res[coin] = (
                                        f"{coin[:-4]}   {coin_count[coin] + 1}   {round(price, 4)}   "
                                        f"${int(quantity * price)} {sayi_formatla(round(volume_24h, 1))} "
                                        f"{istanbul_time}\n"
                                    )
                                else:
                                    coin_res[coin] += (
                                        f"{coin[:-4]}   {coin_count[coin] + 1}   {round(price, 4)}   "
                                        f"${int(quantity * price)} {sayi_formatla(round(volume_24h, 1))} "
                                        f"{istanbul_time}\n"
                                    )

                                if 1:
                                    lines = coin_res[coin].splitlines()
                                    last_20 = "\n".join(lines[-10:]) + "\n" if lines else ""

                                    if coin_count[coin] == 0:
                                        chart = tw_chart(coin)
                                        if chart:
                                            send_photo_with_buttons(MAIN_CHAT_ID, chart, last_20, coin)
                                            # send_photo_with_buttons(BACKUP_CHAT_ID, chart, last_20, coin)
                                    else:
                                        send_msg_with_buttons(last_20, MAIN_CHAT_ID, coin)
                                        # send_msg_with_buttons(last_20, BACKUP_CHAT_ID, coin)

                                    print(
                                        f"📈 {coin} {direction} ${int(quantity * price)} - "
                                        f"Sinyal {coin_count[coin] + 1}"
                                    )

                                # 10K+ islemler icin ozel kanal
                                # if quantity * price > 10000:
                                #     send_msg_10k(f"🚨 BUYUK LIKVIDASYON\n{coin} ${int(quantity*price)}", VIP_CHAT_ID)

                                coin_count[coin] += 1
                            else:
                                print(f"⏹️ {coin} - 40 sinyal limitine ulasti, islem durdu")

                        except Exception as e:
                            print(f"❌ Teknik analiz hatasi ({coin}): {e}")

            except Exception as e:
                print(f"❌ Islem hatasi: {e}")

    except Exception as e:
        print(f"❌ Websocket hatasi: {e}")
    finally:
        ws.close()
        print("🔌 Websocket baglantisi kapatildi")


def test_telegram():
    """Telegram baglantisini test eder."""
    test_message = "🤖 Bot test mesaji - Sistem calisiyor!"
    send_msg_with_buttons(test_message, PERSONAL_CHAT_ID, "BTCUSDT")
    print("📱 Test mesaji gonderildi (butonlarla)")


def test_chart():
    """Grafik API'sini test eder."""
    chart = tw_chart("BTCUSDT")
    if chart:
        send_photo_with_buttons(PERSONAL_CHAT_ID, chart, "📊 Test grafik - BTCUSDT", "BTCUSDT")
        print("📈 Test grafigi gonderildi (butonlarla)")
    else:
        print("❌ Grafik olusturulamadi")


if __name__ == "__main__":
    print("=" * 50)
    print("🚀 BINANCE LIKVIDASYON BOT BASLATILIYOR")
    print("=" * 50)

    print("\n📡 Baglantilar test ediliyor...")
    test_telegram()

    print("\n📊 Grafik API test ediliyor...")
    test_chart()

    print(f"\n💰 Toplam {len(coin_dict)} coin takip ediliyor")
    print(f"📱 Ana kanal: {MAIN_CHAT_ID}")
    print(f"💎 VIP kanal: {VIP_CHAT_ID}")

    print("\n🔄 Websocket baglantisi baslatiliyor...")

    try:
        asyncio.run(binance_liquidations(websocket_uri))
    except KeyboardInterrupt:
        print("\n⏹️ Bot durduruldu (Ctrl+C)")
    except Exception as e:
        print(f"\n❌ Bot hatasi: {e}")
        print("🔄 Yeniden baslatmayi deneyin...")
