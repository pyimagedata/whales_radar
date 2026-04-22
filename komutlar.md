# Whales Radar Bot Komutlari

Bu bot Binance Futures likidasyon akisini websocket ile surekli dinler ve Telegram'a sinyal gonderir.

## Loglari Izleme

```bash
journalctl -u whales-radar -f
```

## Servis Yonetimi

```bash
systemctl start whales-radar
systemctl stop whales-radar
systemctl restart whales-radar
systemctl status whales-radar
systemctl enable whales-radar
systemctl disable whales-radar
```

## Manuel Test

Sunucuda servisi beklemeden terminalden calistirmak icin:

```bash
cd /root/whales_radar
source .venv/bin/activate
python main.py
```

## Ilk Kurulum

```bash
cd /root
git clone <REPO_URL> whales_radar
cd /root/whales_radar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp whales-radar.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable whales-radar
systemctl start whales-radar
```

## Kod Guncelleme

```bash
cd /root/whales_radar
git pull
source .venv/bin/activate
pip install -r requirements.txt
cp whales-radar.service /etc/systemd/system/
systemctl daemon-reload
systemctl restart whales-radar
```

## Kontrol

```bash
systemctl status whales-radar
journalctl -u whales-radar -n 100 --no-pager
```

## Calisma Mantigi

- Servis acildiginda Python botu baslar.
- Bot Telegram test mesaji atar ve chart API erisimini dener.
- Sonrasinda Binance liquidation websocket akisini surekli dinler.
- Servis duserse `Restart=always` ile otomatik yeniden ayaga kalkar.
