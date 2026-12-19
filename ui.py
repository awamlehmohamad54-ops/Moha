# -*- coding: utf-8 -*-
"""
ui.py - شكل الواجهة فقط (ألوان، خطوط، بطاقة العميل، الفاتورة).
لا يحتوي على أي منطق حسابي؛ كل الحسابات في loyalty.py
"""
import html

# ألوان كل فئة: (لون أساسي، لون فاتح للتدرج)
TIER_COLORS = {
    "ذهبي": ("#B8862B", "#EBD08C"),
    "فضي": ("#76838B", "#D9DFE2"),
    "برونزي": ("#93532C", "#DDA57F"),
}

BASE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Readex+Pro:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap');

:root{
  --ink:#12302A; --ink2:#1E4A41; --muted:#5E716B; --rule:#D6DCD5; --paper:#F2F4F1; --surface:#FFFFFF;
  --gold:#B8862B; --silver:#76838B; --bronze:#93532C; --bad:#A3352B; --mint:#CFE3DA;
}
html, body, .stApp, [class*="st-"], button, input, textarea, select {
  font-family: "IBM Plex Sans Arabic", system-ui, sans-serif !important;
}
.stMainBlockContainer, .block-container { max-width: 1120px; padding-top: 1.4rem; }
h1, h2, h3, .kufi { font-family: "Readex Pro", sans-serif !important; color: var(--ink); letter-spacing: 0; }
header[data-testid="stHeader"] { background: transparent; height: 0; }
[data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer { display: none !important; }

/* ===== الترويسة: شريط أخضر غامق مع ثلاث بطاقات مروحة ===== */
.band {
  position: relative; overflow: hidden; border-radius: 22px; background: var(--ink); color: #F2F4F1;
  padding: 44px 44px 40px; display: grid; grid-template-columns: 1.25fr 1fr; gap: 24px; align-items: center;
  min-height: 290px;
}
.band::before {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: radial-gradient(600px 300px at 85% 120%, rgba(184,134,43,.28), transparent 60%);
}
.band h1 { color: #fff !important; font-size: clamp(34px, 5.4vw, 60px); line-height: 1.12; margin: 0 0 14px; padding: 0; }
.band p { color: var(--mint); font-size: 18px; margin: 0; max-width: 40ch; }
.fan { position: relative; height: 220px; }
.fan .mini {
  position: absolute; width: 200px; aspect-ratio: 1.586/1; border-radius: 14px; padding: 16px 18px;
  color: #fff; font: 700 20px "Readex Pro", sans-serif; box-shadow: 0 20px 40px -16px rgba(0,0,0,.6);
  display: flex; flex-direction: column; justify-content: space-between;
}
.fan .mini small { font: 500 13px "IBM Plex Sans Arabic"; opacity: .9; }
.fan .mini b { font-size: 30px; }
.fan .m1 { inset-inline-start: 0; top: 46px; transform: rotate(-9deg); }
.fan .m2 { inset-inline-start: 100px; top: 20px; transform: rotate(-2deg); }
.fan .m3 { inset-inline-start: 200px; top: 0; transform: rotate(6deg); }
@media (max-width: 760px) {
  .band { grid-template-columns: 1fr; padding: 30px 22px; }
  .fan { height: 170px; } .fan .mini { width: 150px; font-size: 15px; padding: 12px 14px; } .fan .mini b { font-size: 22px; }
  .fan .m2 { inset-inline-start: 80px; } .fan .m3 { inset-inline-start: 160px; }
}

/* ===== شريط الأرقام ===== */
.ledger { display: grid; grid-template-columns: repeat(6, 1fr); margin: 18px 0 22px; border-bottom: 1px solid var(--rule); }
.ledger div { padding: 12px 14px 16px; border-inline-start: 1px solid var(--rule); }
.ledger div:first-child { border-inline-start: 0; padding-inline-start: 0; }
.ledger b { display: block; font: 700 28px/1.15 "Readex Pro", sans-serif; color: var(--ink); font-variant-numeric: tabular-nums; }
.ledger span { color: var(--muted); font-size: 14px; }
.ledger .g b { color: var(--gold); } .ledger .s b { color: var(--silver); } .ledger .r b { color: var(--bronze); }
@media (max-width: 760px) {
  .ledger { grid-template-columns: repeat(3, 1fr); }
  .ledger div { border-inline-start: 0; border-top: 1px solid var(--rule); padding-inline-start: 0; }
}

/* ===== التبويبات ===== */
.stTabs [data-baseweb="tab-list"] { gap: 24px; border-bottom: 1px solid var(--rule); }
.stTabs [data-baseweb="tab"] { padding: 10px 0; font-size: 16px; color: var(--muted); }
.stTabs [aria-selected="true"] { color: var(--ink) !important; font-weight: 600; }
.stTabs [data-baseweb="tab-highlight"] { background: var(--gold); height: 3px; }

/* ===== الحقول والأزرار ===== */
.stTextInput input, .stDateInput input, .stNumberInput input, [data-baseweb="select"] > div {
  background: var(--surface) !important; border-radius: 8px !important;
}
.stButton button, .stFormSubmitButton button, .stDownloadButton button {
  background: var(--ink); color: #fff; border: 0; border-radius: 8px; padding: 10px 22px; font-weight: 600;
}
.stButton button:hover, .stFormSubmitButton button:hover, .stDownloadButton button:hover { background: var(--ink2); color: #fff; }
.stButton button:focus-visible, .stFormSubmitButton button:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
.stButton button[kind="secondary"] { background: transparent; color: var(--ink); border: 1px solid var(--rule); }
.stButton button[kind="secondary"]:hover { background: var(--surface); color: var(--ink); border-color: var(--ink); }
[data-testid="stForm"] { background: var(--surface); border: 1px solid var(--rule); border-radius: 14px; padding: 22px; }
[data-testid="stVegaLiteChart"], .vega-embed { direction: ltr !important; }

/* زر اللغة */
.st-key-lang_btn button { background: transparent; color: var(--ink); border: 1px solid var(--rule); padding: 6px 16px; }
.st-key-lang_btn button:hover { background: var(--surface); color: var(--ink); }

.sec { font: 700 24px/1.3 "Readex Pro", sans-serif; color: var(--ink); margin: 8px 0 4px; }
.sub { color: var(--muted); margin: 0 0 16px; }

/* ===== المنتجات ===== */
.prod { border-top: 1px solid var(--rule); padding: 14px 0 6px; }
.prod .pn { margin: 0 0 2px; font: 600 18px "IBM Plex Sans Arabic"; color: var(--ink); }
.prod span { color: var(--muted); font-size: 14px; }
.prod b { font: 700 20px "Readex Pro", sans-serif; color: var(--ink); font-variant-numeric: tabular-nums; }

/* ===== بطاقة العميل (العنصر الأبرز) ===== */
.card {
  position: relative; overflow: hidden; border-radius: 18px; padding: 26px 28px; color: #fff;
  aspect-ratio: 1.586 / 1; max-width: 440px; display: flex; flex-direction: column; justify-content: space-between;
  box-shadow: 0 22px 44px -20px rgba(18,48,42,.6);
}
.card::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: repeating-linear-gradient(115deg, rgba(255,255,255,.07) 0 2px, transparent 2px 9px);
}
.card .top { display: flex; justify-content: space-between; align-items: flex-start; position: relative; z-index: 1; }
.card .tier { font: 700 30px/1 "Readex Pro", sans-serif; }
.card .pct { font: 700 44px/1 "Readex Pro", sans-serif; text-align: end; }
.card .pct small { font-size: 14px; display: block; opacity: .85; font-family: "IBM Plex Sans Arabic"; }
.card .name { font: 600 24px/1.2 "IBM Plex Sans Arabic"; position: relative; z-index: 1; }
.card .meta { display: flex; gap: 22px; font-size: 13px; opacity: .92; position: relative; z-index: 1; }
.card .meta b { display: block; font-size: 18px; font-variant-numeric: tabular-nums; }
.progress { margin-top: 16px; max-width: 440px; }
.progress .bar { height: 10px; background: var(--rule); border-radius: 99px; overflow: hidden; }
.progress .fill { height: 100%; border-radius: 99px; }
.progress p { margin: 8px 0 0; color: var(--muted); font-size: 15px; }

/* ===== الفاتورة ===== */
.receipt { background: var(--surface); border: 1px solid var(--rule); border-radius: 14px; padding: 18px 22px; }
.receipt .row { display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px dashed var(--rule); font-variant-numeric: tabular-nums; }
.receipt .row:last-child { border-bottom: 0; }
.receipt .total { font: 700 24px "Readex Pro", sans-serif; border-top: 2px solid var(--ink); border-bottom: 0; margin-top: 6px; padding-top: 14px; }
.receipt .minus { color: var(--bad); }

/* ===== ملاحظة الترقية في صفحة الدفع ===== */
.upnote { margin-top: 14px; padding: 14px 16px; border-radius: 12px; display: grid; grid-template-columns: 14px 1fr; gap: 12px; align-items: start; background: var(--surface); border: 1px solid var(--rule); }
.upnote .dot { width: 14px; height: 14px; border-radius: 50%; margin-top: 5px; }
.upnote p { margin: 0; color: var(--ink); font-size: 15.5px; line-height: 1.6; }
.upnote.up { border-width: 2px; }
.upnote.up p { font-weight: 600; }

/* ===== الفئات ===== */
.tiers { max-width: 680px; }
.tiers .t { display: grid; grid-template-columns: 18px 1fr auto; gap: 16px; align-items: center; padding: 18px 0; border-bottom: 1px solid var(--rule); }
.tiers .dot { width: 18px; height: 18px; border-radius: 50%; }
.tiers h4 { margin: 0; font: 700 22px "Readex Pro", sans-serif; color: var(--ink); }
.tiers p { margin: 2px 0 0; color: var(--muted); }
.tiers .d { font: 700 30px "Readex Pro", sans-serif; }

@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
</style>
"""


def css(lang):
    """الستايل الأساسي + اتجاه الصفحة حسب اللغة."""
    d = "rtl" if lang == "ar" else "ltr"
    align = "right" if lang == "ar" else "left"
    direction = f"""
<style>
.stMainBlockContainer, .block-container, .stTabs [data-baseweb="tab-list"] {{ direction: {d}; }}
.stMarkdown, .stTextInput, .stNumberInput, .stSelectbox, .stDateInput, .stAlert, .stRadio,
[data-testid="stForm"], label, .stCaption {{ direction: {d}; text-align: {align}; }}
</style>"""
    return BASE_CSS + direction


def money(x):
    """تنسيق المبلغ: 820 بدل 820.0 ، و 95.5 تبقى 95.5"""
    return f"{x:,.2f}".rstrip("0").rstrip(".")


def band(title, tagline, tier_labels):
    """الترويسة مع ثلاث بطاقات (برونزي، فضي، ذهبي)."""
    minis = ""
    for i, (tier, pct) in enumerate([("برونزي", 5), ("فضي", 10), ("ذهبي", 15)], start=1):
        dark, light = TIER_COLORS[tier]
        minis += (f'<div class="mini m{i}" style="background:linear-gradient(135deg,{light} -20%,{dark} 60%)">'
                  f'<span>{tier_labels[tier]}</span><div><b>{pct}%</b></div></div>')
    return (f'<div class="band"><div><h1>{html.escape(title)}</h1><p>{html.escape(tagline)}</p></div>'
            f'<div class="fan" aria-hidden="true">{minis}</div></div>')


def ledger(items):
    """items: قائمة tuples (القيمة، الوصف، الكلاس)."""
    cells = "".join(f'<div class="{c}"><b>{v}</b><span>{html.escape(l)}</span></div>' for v, l, c in items)
    return f'<div class="ledger">{cells}</div>'


def section(title, sub=""):
    s = f'<div class="sec">{html.escape(title)}</div>'
    if sub:
        s += f'<p class="sub">{html.escape(sub)}</p>'
    return s


def product(name_text, category_text, price, cur):
    return (f'<div class="prod"><div class="pn">{html.escape(name_text)}</div>'
            f'<span>{html.escape(category_text)}</span> · <b>{money(price)}</b> <span>{cur}</span></div>')


def member_card(name, tier, tier_label, discount, total, count, pts, t, next_line, pct, next_color):
    """بطاقة العضوية: لونها حسب الفئة + شريط التقدم للفئة التالية."""
    dark, light = TIER_COLORS[tier]
    card = (
        f'<div class="card" style="background:linear-gradient(135deg,{light} -10%,{dark} 55%,{dark} 100%)">'
        f'<div class="top"><div class="tier">{tier_label}</div>'
        f'<div class="pct">{int(discount * 100)}%<small>{t("off")}</small></div></div>'
        f'<div class="name">{html.escape(name)}</div>'
        f'<div class="meta"><div>{t("total")}<b>{money(total)} {t("cur")}</b></div>'
        f'<div>{t("count")}<b>{count}</b></div>'
        f'<div>{t("points")}<b>{pts:,}</b></div></div>'
        "</div>"
    )
    bar = ""
    if next_color:
        bar = (f'<div class="bar"><div class="fill" style="width:{pct:.1f}%;background:{next_color}"></div></div>')
    return card + f'<div class="progress">{bar}<p>{html.escape(next_line)}</p></div>'


def receipt(rows, total_label, total_value):
    """rows: قائمة tuples (الوصف، القيمة، سالب؟)."""
    body = ""
    for label, value, minus in rows:
        cls = "row minus" if minus else "row"
        body += f'<div class="{cls}"><span>{html.escape(label)}</span><span>{value}</span></div>'
    body += f'<div class="row total"><span>{html.escape(total_label)}</span><span>{total_value}</span></div>'
    return f'<div class="receipt">{body}</div>'


def upgrade_note(text, tier, is_upgrade):
    """صندوق يوضّح أثر الشراء على فئة العميل، بلون الفئة."""
    color = TIER_COLORS[tier][0]
    cls = "upnote up" if is_upgrade else "upnote"
    border = f"border-color:{color}" if is_upgrade else ""
    return (f'<div class="{cls}" style="{border}"><span class="dot" style="background:{color}"></span>'
            f'<p>{html.escape(text)}</p></div>')


def tiers_table(rows):
    """rows: قائمة tuples (الفئة بالعربي، الاسم المعروض، الشرط، نسبة الخصم)."""
    out = ""
    for tier, label, cond, pct in rows:
        color = TIER_COLORS[tier][0]
        out += (f'<div class="t"><span class="dot" style="background:{color}"></span>'
                f'<div><h4>{label}</h4><p>{html.escape(cond)}</p></div>'
                f'<span class="d" style="color:{color}">{pct}%</span></div>')
    return f'<div class="tiers">{out}</div>'
