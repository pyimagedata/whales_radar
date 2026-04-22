# Whales Radar

Bu klasorde Binance Futures likidasyon akislarini websocket ile izleyen ve Telegram'a sinyal gecen bot bulunur.

## Dosyalar

- `main.py`: Binance futures liquidation akisini dinleyen ana bot.
- `requirements.txt`: Python bagimliliklari.
- `whales-radar.service`: Sunucuda `systemd` ile surekli calistirmak icin servis dosyasi.
- `komutlar.md`: VPS kurulum, guncelleme ve log komutlari.

## Kurulum

Lokal veya VPS uzerinde:

```bash
cd whales_radar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Manuel Calistirma

```bash
cd whales_radar
source .venv/bin/activate
python main.py
```

## VPS / systemd

Bu bot `trendline_breakout` gibi `systemd` ile ayaga kaldirilabilir. Fark olarak bu bot surekli websocket dinledigi icin `timer` yerine tek bir `service` ile calisir.

Servis kurulum ozeti:

```bash
cp whales-radar.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable whales-radar
systemctl start whales-radar
```

Detayli komutlar icin `komutlar.md` dosyasina bak.

## Notlar

- Veri kaynagi olarak Binance Futures REST API ve websocket kullanilir.
- Bot ilk acilista Telegram test mesaji ve chart API testi yapar.
- Ardindan `!forceOrder@arr` akisini surekli dinler.
- Ilk sinyalde grafik, sonraki sinyallerde mesaj gonderir.
