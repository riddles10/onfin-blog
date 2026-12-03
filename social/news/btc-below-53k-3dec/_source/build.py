"""Bitcoin falls below $53,000 (3 Dec 2026): 4-slide EN set (cover chart, 2 evidence slides, price table), cover in MS, RU, ES,
Telegram images, Instagram story and the Facebook/Instagram slideshow video.  python3 build.py"""
import datetime, json, os, subprocess
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
k = json.load(open(f"{H}/btc_15m.json"))
f = lambda ms: datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc)
C = []
for r in k:
    t = f(r[0]); o, hi, lo, c = map(float, r[1:5])
    C.append([o, hi, lo, c, t.strftime("%H:%M") if t.minute == 0 and t.hour % 4 == 0 else ""])
t24 = {r["symbol"][:-4]: r for r in json.load(open(f"{H}/t24.json"))}
assert C[0][0] == 59921.66 and min(c[2] for c in C) == 50855.0
assert round(float(t24["BTC"]["priceChangePercent"]), 1) == -13.7
RISK = "Not investment advice. Crypto and CFDs are high-risk; you may lose money."
L = {
 "en": dict(tag="Crypto news", head="Bitcoin falls below *$53,000*.", sub="About *$1.8 billion* of crypto positions liquidated in 24 hours, 90% of them longs (CoinGlass).",
            move="-13.7% in 24h", low="Low $50,855", ref="$53,000", loc="en-US",
            foot="15-minute candles, Binance BTC/USDT, 2 to 3 Dec 2026, times in UTC (Cambodia is UTC+7). Change over the 24 hours to 13:43 UTC on 3 Dec."),
 "ms": dict(tag="Berita kripto", head="Bitcoin jatuh di bawah *$53,000*.", sub="Kira-kira *$1.8 bilion* posisi kripto dilikuidasi dalam 24 jam, 90% daripadanya posisi beli (CoinGlass).",
            move="-13.7% dalam 24j", low="Terendah $50,855", ref="$53,000", loc="en-US",
            foot="Lilin 15 minit, Binance BTC/USDT, 2 hingga 3 Dis 2026, waktu UTC (waktu Malaysia ialah UTC+8). Perubahan dalam 24 jam hingga 13:43 UTC pada 3 Dis."),
 "ru": dict(tag="Крипторынок", head="Биткоин упал ниже *$53\u00a0000*.", sub="За сутки ликвидировано около *$1,8 млрд* криптопозиций, 90% из них длинные (CoinGlass).",
            move="-13,7% за сутки", low="Минимум $50\u00a0855", ref="$53\u00a0000", loc="ru-RU",
            foot="15-минутные свечи Binance BTC/USDT, 2 и 3 дек. 2026, время UTC (мск = UTC+3). Изменение за 24 часа до 13:43 UTC 3 декабря."),
 "es": dict(tag="Cripto", head="Bitcoin cae por debajo de *$53,000*.", sub="Cerca de *$1,800 millones* en posiciones cripto liquidadas en 24 horas, el 90% largas (CoinGlass).",
            move="-13.7% en 24 h", low="Mínimo $50,855", ref="$53,000", loc="en-US",
            foot="Velas de 15 minutos, Binance BTC/USDT, 2 y 3 dic 2026, hora UTC (Bogotá es UTC-5). Cambio en las 24 horas hasta las 13:43 UTC del 3 dic."),
}
L["ru"]["foot"] = L["ru"]["foot"].replace("2–3", "2 и 3")
os.makedirs(f"{H}/png", exist_ok=True)
jobs = []
for l, t in L.items():
    jobs.append(dict(out=f"{H}/png/btc-{l}-01.png", p=dict(t="cover", c=C, sym="BTC/USDT", tick=1000, refLab=t["ref"], ref=53000, lowLab=t["low"],
                     hs=78 if l == "en" else 70, **{k: v for k, v in t.items() if k not in ("low", "ref")})))
jobs.append(dict(out=f"{H}/png/btc-en-02.png", p=dict(t="ev", line="Most of it was traders *betting on a rise*.", shot=f"file://{H}/s_liq.png", src="DailyCoin, citing CoinGlass data, 3 Dec 2026",
                 note="Bitcoin alone: about *$1.16 billion* liquidated.")))
jobs.append(dict(out=f"{H}/png/btc-en-03.png", p=dict(t="ev", line="The trigger: a *cryptography warning* from the NSA.", shot=f"file://{H}/s_nsa.png", src="CoinDesk, via Moomoo, 3 Dec 2026",
                 note='Officials added that the findings "do not present an immediate and widespread threat."')))
fmt = {"BTC": lambda v: "$%s" % format(round(v), ","), "ETH": lambda v: "$%s" % format(round(v), ","), "SOL": lambda v: "$%.2f" % v, "XRP": lambda v: "$%.4f" % v}
rows = [[s, fmt[s](float(t24[s]["openPrice"])), fmt[s](float(t24[s]["lowPrice"])), fmt[s](float(t24[s]["lastPrice"])), "%.1f%%" % float(t24[s]["priceChangePercent"])] for s in ("BTC", "SOL", "ETH", "XRP")]
print(rows)
jobs.append(dict(out=f"{H}/png/btc-en-04.png", p=dict(t="table", line="Bitcoin fell *the most* of the big coins.", cols=["", "24h ago", "Low", "Now", "24h"], rows=rows,
                 tfoot="Binance, USDT pairs. 24 hours to 13:43 UTC, 3 Dec 2026.", q="Would your stop loss have survived *this drop?*",
                 follow="Follow @onfinkm for daily market stories.", risk=RISK)))
for j in jobs:
    assert not any(ch in json.dumps(j["p"], ensure_ascii=False) for ch in "—!"), j["out"]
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
