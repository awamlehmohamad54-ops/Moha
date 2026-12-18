# -*- coding: utf-8 -*-
"""
ui.py - شكل الواجهة فقط (ألوان، خطوط، بطاقة العميل، الفاتورة).
ما فيه أي منطق حسابي؛ كل الحسابات في loyalty.py.
"""
import html

# ألوان كل فئة: (لون أساسي، لون فاتح للتدرج)
TIER_COLORS = {
    "ذهبي": ("#B8862B", "#E9CF8A"),
    "فضي": ("#7F8B92", "#D5DBDE"),
    "برونزي": ("#95562F", "#D9A47F"),
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap');

:root{
  --ink:#12302A; --muted:#5E716B; --rule:#D6DCD5; --paper:#F2F4F1; --surface:#FFFFFF;
  --gold:#B8862B; --silver:#7F8B92; --bronze:#95562F; --bad:#A3352B;
}

/* الخط والاتجاه */
html, body, .stApp, [class*="st-"], button, input, textarea, select {
  font-family: "IBM Plex Sans Arabic", system-ui, sans-serif !important;
}
.stMainBlockContainer, .block-container { direction: rtl; max-width: 1080px; padding-top: 2.2rem; }
.stMarkdown, .stTextInput, .stNumberInput, .stSelectbox, .stDateInput, .stAlert,
[data-testid="stMetric"], [data-testid="stForm"], label { direction: rtl; text-align: right; }
h1, h2, h3, .kufi { font-family: "Reem Kufi", serif !important; color: var(--ink); letter-spacing: 0; }
header[data-testid="stHeader"] { background: transparent; }

/* الترويسة */
.hero { padding: 8px 0 26px; border-bottom: 2px solid var(--ink); margin-bottom: 8px; }
.hero h1 { font-size: clamp(34px, 6vw, 58px); line-height: 1.15; margin: 0 0 10px; padding: 0; }
.hero p { color: var(--muted); font-size: 17px; margin: 0; max-width: 52ch; }

/* شريط الأرقام */
.ledger { display: grid; grid-template-columns: repeat(5, 1fr); border-bottom: 1px solid var(--rule); margin: 0 0 26px; }
.ledger div { padding: 16px 14px; border-inline-start: 1px solid var(--rule); }
.ledger div:first-child { border-inline-start: 0; padding-inline-start: 0; }
.ledger b { display: block; font: 700 30px/1.1 "Reem Kufi", serif; color: var(--ink); font-variant-numeric: tabular-nums; }
.ledger span { color: var(--muted); font-size: 14px; }
.ledger .g b { color: var(--gold); } .ledger .s b { color: var(--silver); } .ledger .r b { color: var(--bronze); }
@media (max-width: 640px) {
  .ledger { grid-template-columns: repeat(2, 1fr); }
  .ledger div { border-inline-start: 0; border-top: 1px solid var(--rule); padding-inline-start: 0; }
  .ledger div:first-child { grid-column: 1 / -1; }
}

/* الرسم البياني يرسم من اليسار لليمين داخلياً حتى ما تنقص الأسماء */
[data-testid="stVegaLiteChart"], .vega-embed { direction: ltr !important; }

/* التبويبات */
.stTabs [data-baseweb="tab-list"] { gap: 26px; border-bottom: 1px solid var(--rule); direction: rtl; }
.stTabs [data-baseweb="tab"] { padding: 10px 0; font-size: 16px; color: var(--muted); }
.stTabs [aria-selected="true"] { color: var(--ink) !important; font-weight: 600; }
.stTabs [data-baseweb="tab-highlight"] { background: var(--ink); height: 3px; }

/* الحقول والأزرار */
.stTextInput input, .stDateInput input, [data-baseweb="select"] > div {
  background: var(--surface) !important; border-radius: 8px !important;
}
.stButton button, .stFormSubmitButton button, .stDownloadButton button {
  background: var(--ink); color: #fff; border: 0; border-radius: 8px; padding: 10px 22px; font-weight: 600;
}
.stButton button:hover, .stFormSubmitButton button:hover, .stDownloadButton button:hover { background: #1E4A41; color: #fff; }
.stButton button:focus-visible, .stFormSubmitButton button:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
[data-testid="stForm"] { background: var(--surface); border: 1px solid var(--rule); border-radius: 12px; padding: 22px; }

/* عناوين الأقسام */
.sec { font: 700 24px/1.3 "Reem Kufi", serif; color: var(--ink); margin: 6px 0 4px; }
.sub { color: var(--muted); margin: 0 0 16px; }

/* بطاقة العميل (العنصر الأبرز) */
.card {
  position: relative; overflow: hidden; border-radius: 18px; padding: 26px 28px; color: #fff;
  aspect-ratio: 1.586 / 1; max-width: 430px; display: flex; flex-direction: column; justify-content: space-between;
  box-shadow: 0 18px 40px -18px rgba(18,48,42,.55);
}
.card::after {
  content: ""; position: absolute; inset: 0;
  background: repeating-linear-gradient(115deg, rgba(255,255,255,.07) 0 2px, transparent 2px 9px);
  pointer-events: none;
}
.card .top { display: flex; justify-content: space-between; align-items: flex-start; position: relative; z-index: 1; }
.card .tier { font: 700 30px/1 "Reem Kufi", serif; }
.card .pct { font: 700 44px/1 "Reem Kufi", serif; }
.card .pct small { font-size: 15px; display: block; text-align: left; opacity: .85; font-family: "IBM Plex Sans Arabic"; }
.card .name { font: 600 24px/1.2 "IBM Plex Sans Arabic"; position: relative; z-index: 1; }
.card .meta { display: flex; gap: 22px; font-size: 14px; opacity: .92; position: relative; z-index: 1; }
.card .meta b { display: block; font-size: 19px; font-variant-numeric: tabular-nums; }
.progress { margin-top: 16px; max-width: 430px; }
.progress .bar { height: 10px; background: var(--rule); border-radius: 99px; overflow: hidden; }
.progress .fill { height: 100%; border-radius: 99px; }
.progress p { margin: 8px 0 0; color: var(--muted); font-size: 15px; }

/* الفاتورة */
.receipt { background: var(--surface); border: 1px solid var(--rule); border-radius: 12px; padding: 20px 24px; max-width: 430px; }
.receipt .row { display: flex; justify-content: space-between; padding: 9px 0; border-bottom: 1px dashed var(--rule); font-variant-numeric: tabular-nums; }
.receipt .row:last-child { border-bottom: 0; }
.receipt .total { font: 700 26px "Reem Kufi", serif; border-top: 2px solid var(--ink); border-bottom: 0; margin-top: 6px; padding-top: 14px; }
.receipt .minus { color: var(--bad); }

/* جدول الفئات */
.tiers { display: grid; gap: 0; max-width: 640px; }
.tiers .t { display: grid; grid-template-columns: 18px 1fr auto; gap: 16px; align-items: center; padding: 18px 0; border-bottom: 1px solid var(--rule); }
.tiers .dot { width: 18px; height: 18px; border-radius: 50%; }
.tiers h4 { margin: 0; font: 700 22px "Reem Kufi", serif; color: var(--ink); }
.tiers p { margin: 2px 0 0; color: var(--muted); }
.tiers .d { font: 700 30px "Reem Kufi", serif; }

@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
</style>
"""


def money(x):
    """تنسيق المبلغ: 820 بدل 820.0 ، و 95.5 تبقى 95.5"""
    return f"{x:,.2f}".rstrip("0").rstrip(".")


def hero(title, text):
    return f'<div class="hero"><h1>{html.escape(title)}</h1><p>{html.escape(text)}</p></div>'


def ledger(customers, ops, gold, silver, bronze):
    return (
        '<div class="ledger">'
        f'<div><b>{customers}</b><span>عميل فريد</span></div>'
        f'<div><b>{ops}</b><span>عملية شراء</span></div>'
        f'<div class="g"><b>{gold}</b><span>ذهبي</span></div>'
        f'<div class="s"><b>{silver}</b><span>فضي</span></div>'
        f'<div class="r"><b>{bronze}</b><span>برونزي</span></div>'
        "</div>"
    )


def section(title, sub=""):
    s = f'<div class="sec">{html.escape(title)}</div>'
    if sub:
        s += f'<p class="sub">{html.escape(sub)}</p>'
    return s


def member_card(name, tier, discount, total, count, next_tier, missing, next_min):
    """بطاقة العضوية: لونها حسب الفئة + شريط التقدم للفئة التالية."""
    dark, light = TIER_COLORS[tier]
    card = (
        f'<div class="card" style="background:linear-gradient(135deg,{light} -10%,{dark} 55%,{dark} 100%)">'
        f'<div class="top"><div class="tier">{tier}</div>'
        f'<div class="pct">{int(discount * 100)}%<small>خصم</small></div></div>'
        f'<div class="name">{html.escape(name)}</div>'
        f'<div class="meta"><div>مجموع المشتريات<b>{money(total)} د.أ</b></div>'
        f'<div>عدد المشتريات<b>{count}</b></div></div>'
        "</div>"
    )
    if next_tier:
        pct = max(0, min(100, total / next_min * 100))
        ndark = TIER_COLORS[next_tier][0]
        card += (
            f'<div class="progress"><div class="bar"><div class="fill" style="width:{pct:.1f}%;background:{ndark}"></div></div>'
            f'<p>ناقصه <b>{money(missing)} دينار</b> حتى يصير {next_tier}.</p></div>'
        )
    else:
        card += '<div class="progress"><p>وصل لأعلى فئة.</p></div>'
    return card


def receipt(tier, rate, amount, disc, final):
    return (
        '<div class="receipt">'
        f'<div class="row"><span>الفئة</span><span>{tier}</span></div>'
        f'<div class="row"><span>قيمة الفاتورة</span><span>{money(amount)} د.أ</span></div>'
        f'<div class="row minus"><span>خصم الولاء {int(rate * 100)}%</span><span>- {money(disc)} د.أ</span></div>'
        f'<div class="row total"><span>المبلغ النهائي</span><span>{money(final)} د.أ</span></div>'
        "</div>"
    )


def tiers_table(tiers):
    rows = ""
    for name, v in tiers.items():
        color = TIER_COLORS[name][0]
        cond = "من أول عملية شراء" if v["min_total"] == 0 else f"مجموع مشتريات {v['min_total']} دينار أو أكثر"
        rows += (
            f'<div class="t"><span class="dot" style="background:{color}"></span>'
            f'<div><h4>{name}</h4><p>{cond}</p></div>'
            f'<span class="d" style="color:{color}">{int(v["discount"] * 100)}%</span></div>'
        )
    return f'<div class="tiers">{rows}</div>'
