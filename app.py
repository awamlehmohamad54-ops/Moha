# -*- coding: utf-8 -*-
"""
app.py - واجهة Streamlit لبرنامج ولاء العملاء
التشغيل:  streamlit run app.py
الحسابات في loyalty.py ، والشكل في ui.py ، والنصوص (عربي/إنجليزي) في texts.py
"""
import datetime
import os

import altair as alt
import streamlit as st

import loyalty
import texts
import ui

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "purchases.csv")

st.set_page_config(page_title="Customer Loyalty · برنامج ولاء العملاء", page_icon="🏷️", layout="wide")

# ---------------------------------------------------------------
# الحالة: اللغة، البيانات، السلة
# ---------------------------------------------------------------
if "lang" not in st.session_state:
    st.session_state.lang = "ar"
if "purchases" not in st.session_state:
    data, bad_rows = loyalty.load_purchases(DATA_FILE)
    st.session_state.purchases = data
    st.session_state.bad_rows = bad_rows
if "cart" not in st.session_state:
    st.session_state.cart = {}

lang = st.session_state.lang
t = texts.make_t(lang)
purchases = st.session_state.purchases
cart = st.session_state.cart


def nm(word):
    """ترجمة اسم فئة/قسم/منتج للغة الحالية."""
    return texts.name(word, lang)


def save():
    """حفظ البيانات مع رسالة خطأ واضحة إذا فشل الحفظ."""
    try:
        loyalty.save_purchases(purchases, DATA_FILE)
    except OSError:
        st.error(t("save_error"))


def flash(key):
    """عرض رسالة نجاح محفوظة من قبل إعادة تحميل الصفحة."""
    if key in st.session_state:
        st.success(st.session_state.pop(key))


st.markdown(ui.css(lang), unsafe_allow_html=True)

# زر تبديل اللغة
_, lang_col = st.columns([6, 1])
with lang_col:
    if st.button(t("lang"), key="lang_btn", width="stretch"):
        st.session_state.lang = "en" if lang == "ar" else "ar"
        st.rerun()

if st.session_state.get("bad_rows", 0) > 0:
    st.warning(t("bad_rows", n=st.session_state.bad_rows))

# ---------------------------------------------------------------
# الترويسة وشريط الأرقام
# ---------------------------------------------------------------
tier_labels = {tier: nm(tier) for tier in loyalty.TIERS}
st.markdown(ui.band(t("title"), t("tagline"), tier_labels), unsafe_allow_html=True)

summary = loyalty.tier_summary(purchases)
total_sales = sum(a for _, a, _ in purchases)
st.markdown(
    ui.ledger([
        (len(loyalty.get_unique_customers(purchases)), t("customers"), ""),
        (len(purchases), t("ops"), ""),
        (ui.money(total_sales), t("sales"), ""),
        (summary["ذهبي"], nm("ذهبي"), "g"),
        (summary["فضي"], nm("فضي"), "s"),
        (summary["برونزي"], nm("برونزي"), "r"),
    ]),
    unsafe_allow_html=True,
)

tab_shop, tab_card, tab_report, tab_add, tab_invoice, tab_tiers = st.tabs(
    [t("tab_shop"), t("tab_card"), t("tab_report"), t("tab_add"), t("tab_invoice"), t("tab_tiers")]
)


def customer_picker(key):
    """قائمة العملاء + خيار عميل جديد. ترجع الاسم المكتوب أو المختار."""
    customers = sorted(loyalty.get_unique_customers(purchases))
    choice = st.selectbox(t("customer"), [t("new_customer")] + customers, key=key + "_choice")
    if choice == t("new_customer"):
        return st.text_input(t("new_name"), key=key + "_name", placeholder=t("ph_name"))
    return choice


# ---------------------------------------------------------------
# تبويب 1: المتجر — خطوتان: (1) المنتجات والسلة  (2) صفحة الدفع
# ---------------------------------------------------------------
if "stage" not in st.session_state:
    st.session_state.stage = "cart"
if not cart:
    st.session_state.stage = "cart"


def shop_page():
    """الخطوة 1: اختيار المنتجات والسلة."""
    prod_col, cart_col = st.columns([1.35, 1], gap="large")

    with prod_col:
        st.markdown(ui.section(t("shop_title"), t("shop_sub")), unsafe_allow_html=True)
        categories = []
        for product, (price, category) in loyalty.PRODUCTS.items():
            if category not in categories:
                categories.append(category)
        cat = st.radio(t("category"), ["*"] + categories, horizontal=True, key="cat",
                       format_func=lambda c: t("all") if c == "*" else nm(c))
        for i, (product, (price, category)) in enumerate(loyalty.PRODUCTS.items()):
            if cat != "*" and category != cat:
                continue
            info, qty_box, add_box = st.columns([2.1, 0.9, 1.5], vertical_alignment="bottom")
            with info:
                st.markdown(ui.product(nm(product), nm(category), price, t("cur")), unsafe_allow_html=True)
            with qty_box:
                qty = st.number_input(t("qty"), min_value=1, max_value=99, value=1, step=1,
                                      key=f"qty_{i}", label_visibility="collapsed")
            with add_box:
                if st.button(t("add_cart"), key=f"add_{i}", width="stretch"):
                    try:
                        loyalty.add_to_cart(cart, product, qty)
                        st.session_state.flash_shop = t("added", q=qty, p=nm(product))
                        st.rerun()
                    except ValueError as e:
                        st.error(texts.error(str(e), lang))

    with cart_col:
        st.markdown(ui.section(t("cart")), unsafe_allow_html=True)
        if not cart:
            st.info(t("cart_empty"))
            return
        for j, (product, qty, price, line_total) in enumerate(loyalty.cart_lines(cart)):
            a, b = st.columns([3, 1], vertical_alignment="center")
            a.markdown(f"**{nm(product)}** × {qty}  ·  {ui.money(line_total)} {t('cur')}")
            if b.button(t("remove"), key=f"rm_{j}", type="secondary", width="stretch"):
                loyalty.remove_from_cart(cart, product)
                st.rerun()
        items = sum(cart.values())
        st.markdown(ui.receipt([(t("items"), str(items), False)],
                               t("subtotal"), f"{ui.money(loyalty.cart_total(cart))} {t('cur')}"),
                    unsafe_allow_html=True)
        st.write("")
        go, clear = st.columns([2, 1])
        if go.button(t("to_checkout"), key="to_checkout", type="primary", width="stretch"):
            st.session_state.stage = "checkout"
            st.rerun()
        if clear.button(t("clear_cart"), key="clear", type="secondary", width="stretch"):
            cart.clear()
            st.rerun()


def checkout_page():
    """الخطوة 2: صفحة الدفع — العميل، طريقة الدفع، الخصم، وأثر الشراء على الفئة."""
    st.markdown(ui.section(t("checkout_title"), t("checkout_sub")), unsafe_allow_html=True)
    order_col, pay_col = st.columns([1, 1], gap="large")

    with order_col:
        st.markdown(f"**{t('order')}**")
        st.dataframe([{t("product"): nm(p), t("qty"): q, t("price"): ui.money(pr), t("line"): ui.money(lt)}
                      for p, q, pr, lt in loyalty.cart_lines(cart)],
                     width="stretch", hide_index=True)
        if st.button(t("back"), key="back", type="secondary"):
            st.session_state.stage = "cart"
            st.rerun()

    with pay_col:
        buyer = customer_picker("shop")
        method = st.radio(t("method"), ["cash", "card"], horizontal=True, key="method",
                          format_func=lambda m: t(m))
        subtotal = loyalty.cart_total(cart)
        known = loyalty.total_per_customer(purchases).get((buyer or "").strip(), 0)
        tier = loyalty.classify_customer(known)
        rate = loyalty.get_discount(tier)
        disc = round(subtotal * rate, 2)
        final = round(subtotal - disc, 2)
        st.markdown(ui.receipt(
            [(t("subtotal"), f"{ui.money(subtotal)} {t('cur')}", False),
             (f"{t('discount')} · {nm(tier)} {int(rate * 100)}%", f"- {ui.money(disc)} {t('cur')}", True)],
            t("final"), f"{ui.money(final)} {t('cur')}"), unsafe_allow_html=True)

        # أثر هذا الشراء على فئة العميل
        who = (buyer or "").strip() or t("this_customer")
        try:
            old_t, new_t, next_t, missing = loyalty.upgrade_preview(purchases, who, final)
            if new_t != old_t:
                pct = int(loyalty.get_discount(new_t) * 100)
                st.markdown(ui.upgrade_note(t("up_will", n=who, o=nm(old_t), t=nm(new_t), p=pct), new_t, True),
                            unsafe_allow_html=True)
            elif next_t:
                pct = int(loyalty.get_discount(next_t) * 100)
                st.markdown(ui.upgrade_note(t("up_left", n=who, m=ui.money(missing), t=nm(next_t), p=pct), next_t, False),
                            unsafe_allow_html=True)
            else:
                st.markdown(ui.upgrade_note(t("up_top", n=who), new_t, False), unsafe_allow_html=True)
        except ValueError:
            pass

        st.write("")
        if st.button(t("confirm"), key="confirm", type="primary", width="stretch"):
            try:
                old_tier = loyalty.classify_customer(
                    loyalty.total_per_customer(purchases).get((buyer or "").strip(), 0))
                tier, rate, sub, disc, final = loyalty.checkout(purchases, cart, buyer, datetime.date.today())
                save()
                name_ = buyer.strip()
                msg = t("paid", w=t(method), n=name_, f=ui.money(final), r=int(rate * 100))
                new_tier = loyalty.classify_customer(loyalty.total_per_customer(purchases)[name_])
                if new_tier != old_tier:
                    msg += t("paid_up", t=nm(new_tier))
                st.session_state.flash_shop = msg
                st.session_state.stage = "cart"
                st.rerun()
            except ValueError as e:
                st.error(texts.error(str(e), lang))


with tab_shop:
    flash("flash_shop")
    if st.session_state.stage == "checkout":
        checkout_page()
    else:
        shop_page()

# ---------------------------------------------------------------
# تبويب 2: بطاقة العميل
# ---------------------------------------------------------------
with tab_card:
    customers = sorted(loyalty.get_unique_customers(purchases))
    if not customers:
        st.info(t("no_data"))
    else:
        pick_col, card_col = st.columns([1, 1.25], gap="large")
        with pick_col:
            st.markdown(ui.section(t("card_title"), t("card_sub")), unsafe_allow_html=True)
            query = st.text_input(t("search"), key="card_search").strip()
            matches = [c for c in customers if query.lower() in c.lower()] if query else customers
            if not matches:
                st.warning(t("no_match"))
                matches = customers
            who = st.selectbox(t("customer"), matches, key="card_who")
            history = [(a, d) for n, a, d in purchases if n == who]
            st.markdown(ui.section(t("history")), unsafe_allow_html=True)
            st.dataframe([{t("col_amount"): ui.money(a), t("col_date"): d} for a, d in reversed(history)],
                         width="stretch", hide_index=True)

        total = loyalty.total_per_customer(purchases)[who]
        tier = loyalty.classify_customer(total)
        next_tier, missing = loyalty.amount_to_next_tier(total)
        if next_tier:
            next_line = t("to_next", m=ui.money(missing), t=nm(next_tier))
            pct = total / loyalty.TIERS[next_tier]["min_total"] * 100
            next_color = ui.TIER_COLORS[next_tier][0]
        else:
            next_line, pct, next_color = t("top"), 100, None
        with card_col:
            st.write("")
            st.markdown(ui.member_card(who, tier, nm(tier), loyalty.get_discount(tier), total,
                                       loyalty.count_per_customer(purchases)[who], loyalty.points(total),
                                       t, next_line, pct, next_color),
                        unsafe_allow_html=True)

# ---------------------------------------------------------------
# تبويب 3: التقارير
# ---------------------------------------------------------------
with tab_report:
    if not purchases:
        st.info(t("no_data"))
    else:
        st.markdown(ui.section(t("report_title")), unsafe_allow_html=True)
        report = loyalty.build_report(purchases)
        tiers_order = list(loyalty.TIERS.keys())
        colors = alt.Scale(domain=[nm(x) for x in tiers_order],
                           range=[ui.TIER_COLORS[x][0] for x in tiers_order])

        c1, c2 = st.columns([1.3, 1], gap="large")
        with c1:
            st.markdown(f"**{t('by_customer')}**")
            data = [{"c": r["العميل"], "v": r["مجموع المشتريات"], "k": nm(r["الفئة"])} for r in report]
            base = alt.Chart(alt.Data(values=data)).encode(
                y=alt.Y("c:N", sort=alt.EncodingSortField(field="v", order="descending"), title=None,
                        axis=alt.Axis(orient="right" if lang == "ar" else "left", labelFontSize=14,
                                      labelPadding=8, domain=False, ticks=False)),
                x=alt.X("v:Q", title=None, scale=alt.Scale(reverse=(lang == "ar")),
                        axis=alt.Axis(grid=True, gridColor="#D6DCD5", tickCount=4, domain=False, labelColor="#5E716B")),
            )
            bars = base.mark_bar(size=18, cornerRadius=4).encode(
                color=alt.Color("k:N", scale=colors, legend=None),
                tooltip=[alt.Tooltip("c:N", title=t("col_customer")),
                         alt.Tooltip("v:Q", title=t("col_total"), format=",.2f"),
                         alt.Tooltip("k:N", title=t("col_tier"))])
            labels = base.mark_text(align="right" if lang == "ar" else "left", dx=-6 if lang == "ar" else 6,
                                    fontSize=12, color="#12302A").encode(text=alt.Text("v:Q", format=",.0f"))
            st.altair_chart((bars + labels).properties(height=40 * len(data) + 20)
                            .configure_view(strokeWidth=0).configure(background="transparent"),
                            width="stretch")
        with c2:
            st.markdown(f"**{t('by_month')}**")
            months = loyalty.monthly_sales(purchases)
            mdata = [{"m": m, "v": round(v, 2)} for m, v in months.items()]
            mchart = alt.Chart(alt.Data(values=mdata)).mark_bar(
                size=28, color="#12302A", cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
                x=alt.X("m:N", title=None, sort=None, axis=alt.Axis(labelAngle=0, domain=False, ticks=False)),
                y=alt.Y("v:Q", title=None, axis=alt.Axis(gridColor="#D6DCD5", tickCount=4, domain=False)),
                tooltip=[alt.Tooltip("m:N", title=t("month")), alt.Tooltip("v:Q", title=t("sales"), format=",.2f")])
            st.altair_chart(mchart.properties(height=40 * len(data) + 20)
                            .configure_view(strokeWidth=0).configure(background="transparent"),
                            width="stretch")

        tier_filter = st.selectbox(t("filter"), ["*"] + tiers_order,
                                   format_func=lambda x: t("all") if x == "*" else nm(x))
        rows = [r for r in report if tier_filter == "*" or r["الفئة"] == tier_filter]
        if rows:
            st.dataframe([{
                t("col_customer"): r["العميل"], t("col_count"): r["عدد المشتريات"],
                t("col_total"): ui.money(r["مجموع المشتريات"]), t("col_tier"): nm(r["الفئة"]),
                t("col_disc"): r["نسبة الخصم"], t("col_points"): loyalty.points(r["مجموع المشتريات"]),
                t("col_next"): nm(r["الفئة التالية"]), t("col_missing"): ui.money(r["المبلغ الناقص"]),
            } for r in rows], width="stretch", hide_index=True)
        else:
            st.info(t("none_in_tier"))

        st.download_button(t("download"),
                           data=open(DATA_FILE, "rb").read() if os.path.exists(DATA_FILE) else b"",
                           file_name="purchases.csv", mime="text/csv")

# ---------------------------------------------------------------
# تبويب 4: تسجيل سريع + آخر العمليات + تراجع
# ---------------------------------------------------------------
with tab_add:
    form_col, list_col = st.columns([1, 1], gap="large")
    with form_col:
        st.markdown(ui.section(t("add_title"), t("add_sub")), unsafe_allow_html=True)
        with st.form("add_form", clear_on_submit=True):
            name = st.text_input(t("customer_name"), placeholder=t("ph_name"))
            amount = st.text_input(t("amount"), placeholder=t("ph_amount"))
            date = st.date_input(t("date"), value=datetime.date.today())
            submitted = st.form_submit_button(t("save"), type="primary", width="stretch")
        if submitted:
            try:
                old_total = loyalty.total_per_customer(purchases).get(name.strip(), 0)
                old_tier = loyalty.classify_customer(old_total)
                record = loyalty.add_purchase(purchases, name, amount, date)
                save()
                new_tier = loyalty.classify_customer(loyalty.total_per_customer(purchases)[record[0]])
                msg = t("saved", n=record[0], a=ui.money(record[1]))
                if new_tier != old_tier and old_total > 0:
                    msg += t("upgraded", n=record[0], o=nm(old_tier), t=nm(new_tier))
                st.session_state.flash_add = msg
                st.rerun()
            except ValueError as e:
                st.error(texts.error(str(e), lang))
        flash("flash_add")

    with list_col:
        st.markdown(ui.section(t("recent")), unsafe_allow_html=True)
        if purchases:
            st.dataframe([{t("col_customer"): n, t("col_amount"): ui.money(a), t("col_date"): d}
                          for n, a, d in reversed(purchases[-8:])],
                         width="stretch", hide_index=True)
            if st.button(t("undo"), key="undo", type="secondary"):
                try:
                    n, a, d = loyalty.remove_last_purchase(purchases)
                    save()
                    st.session_state.flash_add = t("undone", n=n, a=ui.money(a))
                    st.rerun()
                except ValueError as e:
                    st.error(texts.error(str(e), lang))
        else:
            st.info(t("no_data"))

# ---------------------------------------------------------------
# تبويب 5: حاسبة الخصم
# ---------------------------------------------------------------
with tab_invoice:
    form_col, result_col = st.columns([1, 1], gap="large")
    with form_col:
        st.markdown(ui.section(t("inv_title"), t("inv_sub")), unsafe_allow_html=True)
        target = customer_picker("inv")
        inv_amount = st.text_input(t("inv_amount"), key="inv_amount", placeholder="200")
        calc = st.button(t("calc"), key="calc", type="primary", width="stretch")
    with result_col:
        if calc:
            try:
                tier, rate, disc, final = loyalty.apply_discount(purchases, target, inv_amount)
                amount = loyalty.validate_amount(inv_amount)
                st.markdown(ui.section(target.strip()), unsafe_allow_html=True)
                st.markdown(ui.receipt(
                    [(t("tier"), nm(tier), False),
                     (t("bill"), f"{ui.money(amount)} {t('cur')}", False),
                     (f"{t('discount')} {int(rate * 100)}%", f"- {ui.money(disc)} {t('cur')}", True)],
                    t("final"), f"{ui.money(final)} {t('cur')}"), unsafe_allow_html=True)
                total = loyalty.total_per_customer(purchases).get(target.strip(), 0)
                nxt, missing = loyalty.amount_to_next_tier(total)
                if nxt:
                    st.caption(t("to_next", m=ui.money(missing), t=nm(nxt)))
            except ValueError as e:
                st.error(texts.error(str(e), lang))
        else:
            st.markdown(f'<p class="sub" style="margin-top:46px">{t("inv_hint")}</p>', unsafe_allow_html=True)

# ---------------------------------------------------------------
# تبويب 6: الفئات
# ---------------------------------------------------------------
with tab_tiers:
    st.markdown(ui.section(t("tiers_title"), t("tiers_sub")), unsafe_allow_html=True)
    rows = []
    for tier, v in loyalty.TIERS.items():
        cond = t("from_first") if v["min_total"] == 0 else t("from_total", m=v["min_total"])
        rows.append((tier, nm(tier), cond, int(v["discount"] * 100)))
    st.markdown(ui.tiers_table(rows), unsafe_allow_html=True)
