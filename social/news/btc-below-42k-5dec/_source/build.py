"""Bitcoin crashes to $42,000 (4 to 5 Dec 2026): 4-slide EN set (cover chart, 29-minute zoom, CoinGlass evidence, price table), cover in MS, RU, ES,
Telegram images, Instagram story and the Facebook/Instagram slideshow video.  python3 build.py"""
import datetime, json, os, subprocess
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
k = json.load(open(f"{H}/btc_15m.json")); k1 = json.load(open(f"{H}/btc_1m.json"))
f = lambda ms: datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc)
def cand(rows, lab):
    out = []
    for r in rows:
        t = f(r[0]); o, hi, lo, c = map(float, r[1:5]); out.append([o, hi, lo, c, t.strftime("%H:%M") if lab(t) else ""])
    return out
C = cand(k, lambda t: t.minute == 0 and t.hour % 4 == 0)
Z = cand([r for r in k1 if "2026-12-04 22:20" <= f(r[0]).strftime("%Y-%m-%d %H:%M") <= "2026-12-04 23:40"], lambda t: t.minute % 20 == 0 and t.strftime("%H:%M") != "22:20")
t24 = {r["symbol"][:-4]: r for r in json.load(open(f"{H}/t24.json"))}
assert min(c[2] for c in C) == 42000.0 and min(c[2] for c in Z) == 42000.0
assert round(float(t24["BTC"]["priceChangePercent"]), 1) == -14.1 and float(t24["BTC"]["lastPrice"]) == 44694.62
RISK = "Not investment advice. Crypto and CFDs are high-risk; you may lose money."
L = {
 "en": dict(tag="Crypto news", head="Bitcoin crashes to *$42,000*.", sub="About *$3.6 billion* of crypto positions liquidated in 24 hours (CoinGlass).",
            move="-14.1% in 24h", low="Low $42,000", loc="en-US",
            foot="15-minute candles, Binance BTC/USDT, 4 to 5 Dec 2026, times in UTC (Cambodia is UTC+7). Change over the 24 hours to 04:38 UTC on 5 Dec."),
 "ms": dict(tag="Berita kripto", head="Bitcoin jatuh ke *$42,000*.", sub="Kira-kira *$3.6 bilion* posisi kripto dilikuidasi dalam 24 jam (CoinGlass).",
            move="-14.1% dalam 24j", low="Terendah $42,000", loc="en-US",
            foot="Lilin 15 minit, Binance BTC/USDT, 4 hingga 5 Dis 2026, waktu UTC (waktu Malaysia ialah UTC+8). Perubahan dalam 24 jam hingga 04:38 UTC pada 5 Dis."),
 "ru": dict(tag="Крипторынок", head="Биткоин обвалился до *$42\u00a0000*.", sub="За сутки ликвидировано около *$3,6 млрд* криптопозиций (CoinGlass).",
            move="-14,1% за сутки", low="Минимум $42\u00a0000", loc="ru-RU",
            foot="15-минутные свечи Binance BTC/USDT, 4 и 5 дек. 2026, время UTC (мск = UTC+3). Изменение за 24 часа до 04:38 UTC 5 декабря."),
 "es": dict(tag="Cripto", head="Bitcoin se desploma hasta *$42,000*.", sub="Cerca de *$3,600 millones* en posiciones cripto liquidadas en 24 horas (CoinGlass).",
            move="-14.1% en 24 h", low="Mínimo $42,000", loc="en-US",
            foot="Velas de 15 minutos, Binance BTC/USDT, 4 y 5 dic 2026, hora UTC (Bogotá es UTC-5). Cambio en las 24 horas hasta las 04:38 UTC del 5 dic."),
}
os.makedirs(f"{H}/png", exist_ok=True)
jobs = []
for l, t in L.items():
    jobs.append(dict(out=f"{H}/png/btc-{l}-01.png", p=dict(t="cover", c=C, sym="BTC/USDT", tick=1000, lowLab=t["low"], hs=80 if l != "es" else 72,
                     **{k: v for k, v in t.items() if k != "low"})))
jobs.append(dict(out=f"{H}/png/btc-en-02.png", p=dict(t="cover", c=Z, sym="BTC/USDT, 1-minute", tick=1000, lowLab="$42,000 at 23:09", move="-12.1%", loc="en-US", hs=72,
                 tag="29 minutes", head="From *$47,768* to *$42,000*.", sub="Bitcoin's sharpest fall came late on 4 December, from 22:40 to 23:09 UTC (05:40 to 06:09 Cambodia time).",
                 foot="1-minute candles, Binance BTC/USDT, 4 Dec 2026, 22:20 to 23:40 UTC. Move from the 22:40 high to the 23:09 low.")))
jobs.append(dict(out=f"{H}/png/btc-en-03.png", p=dict(t="ev", line="*$3.6 billion* of leveraged bets wiped out in a day.", shot=f"file://{H}/s_liq.png", src="Coin Edition, citing CoinGlass data, 5 Dec 2026",
                 note="Bitcoin alone: about *$2.08 billion* (Coin Edition).")))
fmt = {"BTC": lambda v: "$%s" % format(round(v), ","), "ETH": lambda v: "$%s" % format(round(v), ","), "SOL": lambda v: "$%.2f" % v, "XRP": lambda v: "$%.4f" % v}
rows = [[s, fmt[s](float(t24[s]["openPrice"])), fmt[s](float(t24[s]["lowPrice"])), fmt[s](float(t24[s]["lastPrice"])), "%.1f%%" % float(t24[s]["priceChangePercent"])] for s in ("SOL", "BTC", "XRP", "ETH")]
print(rows)
jobs.append(dict(out=f"{H}/png/btc-en-04.png", p=dict(t="table", line="The big coins fell *11% to 16%* in a day.", cols=["", "24h ago", "Low", "Now", "24h"], rows=rows,
                 tfoot="Binance, USDT pairs. 24 hours to 04:38 UTC, 5 Dec 2026.", q="How are you managing risk in *this market?*",
                 follow="Follow @onfinkm for daily market stories.", risk=RISK)))
for j in jobs:
    assert not any(ch in json.dumps(j["p"], ensure_ascii=False) for ch in "\u2014!"), j["out"]
json.dump(jobs, open(f"{H}/jobs.json", "w"), ensure_ascii=False)
subprocess.run(["node", f"{H}/render.js", f"{H}/card.html", f"{H}/jobs.json"], check=True)
jpg = lambda src, dst: Image.open(src).convert("RGB").save(dst, quality=92)
for i in (1, 2, 3, 4): jpg(f"{H}/png/btc-en-{i:02d}.png", f"{R}/evidence/btc-en-{i:02d}.jpg")
for l in L:
    jpg(f"{H}/png/btc-{l}-01.png", f"{R}/tg/btc-tg-{l}.jpg")
    if l != "en": jpg(f"{H}/png/btc-{l}-01.png", f"{R}/evidence/btc-{l}-01.jpg")
st = Image.new("RGB", (1080, 1920), (0, 0, 0)); st.paste(Image.open(f"{H}/png/btc-en-01.png").convert("RGB"), (0, 285)); st.save(f"{R}/ig/btc-story-en.jpg", quality=92)
ims = [Image.open(f"{H}/png/btc-en-{i:02d}.png").convert("RGB") for i in (1, 2, 3, 4)] + [Image.open(f"{H}/png/btc-{l}-01.png").convert("RGB") for l in ("ms", "ru", "es")]
w = 360; hh = 450; sh = Image.new("RGB", (w * 4 + 30, hh * 2 + 10), "white")
for i, im in enumerate(ims): sh.paste(im.resize((w, hh)), ((i % 4) * (w + 10), (i // 4) * (hh + 10)))
sh.save(f"{R}/sheet.jpg", quality=88)
