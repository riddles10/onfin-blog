"""Fact check: "Satoshi-era whale sold $326 million of bitcoin" (posts on X, 2 Dec 2026). 4-slide EN set + cover in MS, RU, ES,
Telegram images, Instagram story and the Facebook/Instagram slideshow video.  python3 build.py"""
import json, os, subprocess
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
# blockchain facts (mempool.space API, saved next to this script)
tx = {t["txid"][:8]: t for t in json.load(open(f"{H}/txs_3EWzjku2AgTwZD3ow3iSp11HbExxE24cRH.json"))}
assert tx["d06e15c0"]["status"]["block_time"] == 1790377469 and tx["e3d8275a"]["status"]["block_time"] == 1795815938
im = Image.open(f"{H}/x_post.png"); top = im.crop((0, 0, 1096, 632)); ts = im.crop((0, 1140, 1096, 1200))
x = Image.new("RGB", (1096, 692), "white"); x.paste(top, (0, 0)); x.paste(ts, (0, 632)); x.save(f"{H}/x_post_crop.png")
RISK = "Not investment advice. Crypto and CFDs are high-risk; you may lose money."
L = {
 "en": dict(tag="Fact check", head="Did a Satoshi-era whale just sell *$326 million* of bitcoin?",
            verdict="Verdict: *misleading*", why="The blockchain shows a transfer, not a sale, from a wallet that received the coins in September 2026, not 16 years ago."),
 "ms": dict(tag="Semak fakta", head="Adakah paus era Satoshi baru menjual bitcoin bernilai *$326 juta*?",
            verdict="Keputusan: *mengelirukan*", why="Blockchain menunjukkan pemindahan, bukan jualan, daripada dompet yang menerima syiling itu pada September 2026, bukan 16 tahun lalu."),
 "ru": dict(tag="Проверка фактов", head="Кит эпохи Сатоши продал биткоины на *$326 млн*?",
            verdict="Вердикт: *вводит в заблуждение*", why="Блокчейн показывает перевод, а не продажу, с кошелька, который получил эти монеты в сентябре 2026 года, а не 16 лет назад."),
 "es": dict(tag="Verificación", head="¿Una ballena de la era Satoshi vendió *$326 millones* en bitcoin?",
            verdict="Veredicto: *engañoso*", why="La blockchain muestra una transferencia, no una venta, desde una billetera que recibió las monedas en septiembre de 2026, no hace 16 años."),
}
os.makedirs(f"{H}/png", exist_ok=True)
jobs = [dict(out=f"{H}/png/wh-{l}-01.png", p=dict(t="fc", post=f"file://{H}/x_post_crop.png", hs=66 if l == "en" else 58, ptop=470 if l != "ru" else 420, ph=520, **t)) for l, t in L.items()]
jobs.append(dict(out=f"{H}/png/wh-en-02.png", p=dict(t="ev", line="The wallet got these coins *two months ago*, not 16 years ago.", shot=f"file://{H}/s_mempool2.png", 
                 src="mempool.space, address 3EWzjku2AgTwZD3ow3iSp11HbExxE24cRH (cropped to its only 2 transactions). Times in UTC.",
                 note="In: 5,453.9 BTC on *25 Sep 2026*. Out: all of it on *27 Nov 2026*.")))
jobs.append(dict(out=f"{H}/png/wh-en-03.png", p=dict(t="tl", line="What the blockchain *actually shows*.", rows=[
    ["25 Sep 2026", "23:04 UTC", 0, "5,453.9 BTC arrive at the wallet."],
    ["27 Nov 2026", "21:45 UTC", 0, "All 5,453.9 BTC move to a new address, worth about *$326 million* at the time."],
    ["2 Dec 2026", "12:46 UTC", 1, "Posts on X say a 16-year holder \"sold every last coin\"."],
    ["2 Dec 2026", "22:38 UTC", 0, "The coins move again, to another address."]],
    note="This wallet type only became possible with Bitcoin's *SegWit upgrade in 2017*.",
    foot="Sources: mempool.space blockchain data; Binance BTC/USDT at 21:45 UTC on 27 Nov ($59,810).")))
jobs.append(dict(out=f"{H}/png/wh-en-04.png", p=dict(t="ls", line="A transfer is *not a sale*.",
    sub="The blockchain shows coins moving between addresses. It does not show who owns them or whether anything was sold.",
    lh="Before you trust a whale post, check:", items=["*When* the transaction happened", "*How long* the wallet really held the coins", "*Where* the coins went next"],
    q="Did this post reach *your feed* too?", follow="Follow @onfinkm for fact checks like this.", risk=RISK)))
for j in jobs:
    assert not any(ch in json.dumps(j["p"], ensure_ascii=False) for ch in "—–!"), j["out"]
json.dump(jobs, open(f"{H}/jobs.json", "w"), ensure_ascii=False)
subprocess.run(["node", f"{H}/render.js", f"{H}/card.html", f"{H}/jobs.json"], check=True)
jpg = lambda src, dst: Image.open(src).convert("RGB").save(dst, quality=92)
for i in (1, 2, 3, 4): jpg(f"{H}/png/wh-en-{i:02d}.png", f"{R}/evidence/wh-en-{i:02d}.jpg")
for l in L:
    jpg(f"{H}/png/wh-{l}-01.png", f"{R}/tg/wh-tg-{l}.jpg")
    if l != "en": jpg(f"{H}/png/wh-{l}-01.png", f"{R}/evidence/wh-{l}-01.jpg")
st = Image.new("RGB", (1080, 1920), (0, 0, 0)); st.paste(Image.open(f"{H}/png/wh-en-01.png").convert("RGB"), (0, 285)); st.save(f"{R}/ig/wh-story-en.jpg", quality=92)
ims = [Image.open(f"{H}/png/wh-en-{i:02d}.png").convert("RGB") for i in (1, 2, 3, 4)] + [Image.open(f"{H}/png/wh-{l}-01.png").convert("RGB") for l in ("ms", "ru", "es")]
w = 360; hh = 450; sh = Image.new("RGB", (w * 4 + 30, hh * 2 + 10), "white")
for i, im in enumerate(ims): sh.paste(im.resize((w, hh)), ((i % 4) * (w + 10), (i // 4) * (hh + 10)))
sh.save(f"{R}/sheet.jpg", quality=88)
