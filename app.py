# -*- coding: utf-8 -*-
"""
app.py - واجهة Streamlit لبرنامج ولاء العملاء
التشغيل:  streamlit run app.py
الحسابات كلها في loyalty.py ، والشكل في ui.py
"""
import datetime
import os

import altair as alt
import streamlit as st

import loyalty
import ui

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "purchases.csv")

st.set_page_config(page_title="برنامج ولاء العملاء", page_icon="🏷️", layout="wide")
st.markdown(ui.CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------
# تحميل البيانات مرة واحدة عند فتح التطبيق
# ---------------------------------------------------------------
if "purchases" not in st.session_state:
    data, bad_rows = loyalty.load_purchases(DATA_FILE)
    st.session_state.purchases = data
    st.session_state.bad_rows = bad_rows

purchases = st.session_state.purchases

if st.session_state.get("bad_rows", 0) > 0:
    st.warning(f"تم تجاهل {st.session_state.bad_rows} سطر غير صالح في ملف البيانات.")

# ---------------------------------------------------------------
# الترويسة وشريط الأرقام
# ---------------------------------------------------------------
st.markdown(
    ui.hero(
        "برنامج ولاء العملاء",
        "سجّل مشتريات العملاء، واعرف فئة كل عميل والخصم اللي بيستحقه، وكم ناقصه حتى يترقى.",
    ),
    unsafe_allow_html=True,
)

summary = loyalty.tier_summary(purchases)
st.markdown(
    ui.ledger(
        len(loyalty.get_unique_customers(purchases)),
        len(purchases),
        summary["ذهبي"],
        summary["فضي"],
        summary["برونزي"],
    ),
    unsafe_allow_html=True,
)

tab_add, tab_card, tab_report, tab_invoice, tab_tiers = st.tabs(
    ["تسجيل شراء", "بطاقة العميل", "تقرير العملاء", "فاتورة بخصم", "الفئات"]
)

# ---------------------------------------------------------------
# تبويب 1: تسجيل عملية شراء
# ---------------------------------------------------------------
with tab_add:
    # في الاتجاه من اليمين لليسار، العمود الأول بيظهر على اليمين (وأول إشي على الموبايل)
    form_col, list_col = st.columns([1, 1], gap="large")
    with form_col:
        st.markdown(ui.section("تسجيل عملية شراء", "كل عملية بتنحفظ وبتغيّر فئة العميل تلقائياً."),
                    unsafe_allow_html=True)
        with st.form("add_form", clear_on_submit=True):
            name = st.text_input("اسم العميل", placeholder="مثال: سارة")
            amount = st.text_input("المبلغ بالدينار", placeholder="مثال: 120 أو 45.5")
            date = st.date_input("التاريخ", value=datetime.date.today())
            submitted = st.form_submit_button("تسجيل الشراء", use_container_width=True)

        if "flash" in st.session_state:
            st.success(st.session_state.pop("flash"))

        if submitted:
            try:
                old_total = loyalty.total_per_customer(purchases).get(name.strip(), 0)
                old_tier = loyalty.classify_customer(old_total)
                record = loyalty.add_purchase(purchases, name, amount, date)
                loyalty.save_purchases(purchases, DATA_FILE)
                new_tier = loyalty.classify_customer(loyalty.total_per_customer(purchases)[record[0]])
                # نحفظ الرسالة ونعيد تحميل الصفحة حتى تتحدث الأرقام فوق
                msg = f"تم تسجيل شراء {record[0]} بمبلغ {ui.money(record[1])} دينار."
                if new_tier != old_tier and old_total > 0:
                    msg += f" مبروك! {record[0]} ترقّى من {old_tier} إلى {new_tier}."
                st.session_state.flash = msg
                st.rerun()
            except ValueError as e:
                st.error(str(e))
            except OSError:
                st.error("تعذّر حفظ الملف. تأكد إن الملف مش مفتوح ببرنامج ثاني.")

    with list_col:
        st.markdown(ui.section("آخر العمليات"), unsafe_allow_html=True)
        if purchases:
            last = list(reversed(purchases[-8:]))
            st.dataframe(
                [{"العميل": n, "المبلغ (د.أ)": ui.money(a), "التاريخ": d} for n, a, d in last],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("ما في مشتريات لسا. سجّل أول عملية شراء من النموذج.")

# ---------------------------------------------------------------
# تبويب 2: بطاقة العميل
# ---------------------------------------------------------------
with tab_card:
    customers = sorted(loyalty.get_unique_customers(purchases))
    if not customers:
        st.info("سجّل مشتريات أولاً حتى تظهر بطاقات العملاء.")
    else:
        pick_col, card_col = st.columns([1, 1.25], gap="large")
        with pick_col:
            st.markdown(ui.section("بطاقة العميل", "اختر عميلاً لتشوف فئته وخصمه وكم ناقصه حتى يترقى."),
                        unsafe_allow_html=True)
            who = st.selectbox("العميل", customers, key="card_who")
        totals = loyalty.total_per_customer(purchases)
        counts = loyalty.count_per_customer(purchases)
        total = totals[who]
        tier = loyalty.classify_customer(total)
        next_tier, missing = loyalty.amount_to_next_tier(total)
        next_min = loyalty.TIERS[next_tier]["min_total"] if next_tier else 0
        with card_col:
            st.markdown(
                ui.member_card(who, tier, loyalty.get_discount(tier), total, counts[who],
                               next_tier, missing, next_min),
                unsafe_allow_html=True,
            )

# ---------------------------------------------------------------
# تبويب 3: تقرير العملاء
# ---------------------------------------------------------------
with tab_report:
    if not purchases:
        st.info("سجّل مشتريات أولاً حتى يظهر التقرير.")
    else:
        total_sales = sum(a for _, a, _ in purchases)
        st.markdown(ui.section("تقرير العملاء", f"إجمالي المبيعات {ui.money(total_sales)} دينار."),
                    unsafe_allow_html=True)

        report = loyalty.build_report(purchases)

        # رسم بياني: مجموع كل عميل، ملوّن حسب فئته
        chart_data = [{"العميل": r["العميل"], "المجموع": r["مجموع المشتريات"], "الفئة": r["الفئة"]}
                      for r in report]
        tiers_order = list(loyalty.TIERS.keys())
        base = alt.Chart(alt.Data(values=chart_data)).encode(
            y=alt.Y("العميل:N", sort=alt.EncodingSortField(field="المجموع", order="descending"), title=None,
                    axis=alt.Axis(orient="right", labelFontSize=15, labelPadding=10, domain=False, ticks=False)),
            x=alt.X("المجموع:Q", title=None, scale=alt.Scale(reverse=True),
                    axis=alt.Axis(grid=True, gridColor="#D6DCD5", tickCount=4, domain=False, labelColor="#5E716B")),
        )
        bars = base.mark_bar(size=20, cornerRadiusTopLeft=4, cornerRadiusBottomLeft=4).encode(
            color=alt.Color("الفئة:N", legend=None,
                            scale=alt.Scale(domain=tiers_order,
                                            range=[ui.TIER_COLORS[t][0] for t in tiers_order])),
            tooltip=[alt.Tooltip("العميل:N"), alt.Tooltip("المجموع:Q", format=",.2f"), alt.Tooltip("الفئة:N")],
        )
        labels = base.mark_text(align="right", dx=-6, fontSize=13, color="#12302A").encode(
            text=alt.Text("المجموع:Q", format=",.0f"))
        chart = (
            (bars + labels)
            .properties(height=46 * len(chart_data) + 20, padding={"left": 10, "right": 10, "top": 6, "bottom": 6})
            .configure_view(strokeWidth=0)
            .configure(font="IBM Plex Sans Arabic", background="transparent")
        )
        st.altair_chart(chart, use_container_width=True)

        tier_filter = st.selectbox("عرض فئة", ["الكل"] + tiers_order)
        if tier_filter != "الكل":
            report = [row for row in report if row["الفئة"] == tier_filter]
        if report:
            st.dataframe(report, use_container_width=True, hide_index=True)
        else:
            st.info(f"ما في عملاء بفئة {tier_filter} حالياً.")

        st.download_button(
            "تحميل البيانات CSV",
            data=open(DATA_FILE, "rb").read() if os.path.exists(DATA_FILE) else b"",
            file_name="purchases.csv",
            mime="text/csv",
        )

# ---------------------------------------------------------------
# تبويب 4: حساب فاتورة بخصم
# ---------------------------------------------------------------
with tab_invoice:
    form_col, result_col = st.columns([1, 1], gap="large")
    with form_col:
        st.markdown(ui.section("فاتورة جديدة بخصم الولاء", "العميل الجديد بياخذ خصم البرونزي."),
                    unsafe_allow_html=True)
        customers = sorted(loyalty.get_unique_customers(purchases))
        choice = st.selectbox("العميل", ["عميل جديد"] + customers, key="inv_choice")
        new_name = ""
        if choice == "عميل جديد":
            new_name = st.text_input("اسم العميل الجديد", key="inv_name")
        inv_amount = st.text_input("قيمة الفاتورة بالدينار", key="inv_amount", placeholder="مثال: 200")
        calc = st.button("احسب الخصم", use_container_width=True)

    with result_col:
        if calc:
            target = new_name if choice == "عميل جديد" else choice
            try:
                tier, rate, disc, final = loyalty.apply_discount(purchases, target, inv_amount)
                amount = loyalty.validate_amount(inv_amount)
                st.markdown(ui.section(target.strip()), unsafe_allow_html=True)
                st.markdown(ui.receipt(tier, rate, amount, disc, final), unsafe_allow_html=True)
                total = loyalty.total_per_customer(purchases).get(target.strip(), 0)
                nxt, missing = loyalty.amount_to_next_tier(total)
                if nxt:
                    st.caption(f"ناقصه {ui.money(missing)} دينار حتى يصير {nxt}.")
            except ValueError as e:
                st.error(str(e))
        else:
            st.markdown('<p class="sub" style="margin-top:46px">الفاتورة بتظهر هون بعد ما تحسب الخصم.</p>',
                        unsafe_allow_html=True)

# ---------------------------------------------------------------
# تبويب 5: شرح الفئات
# ---------------------------------------------------------------
with tab_tiers:
    st.markdown(ui.section("كيف نصنّف العملاء؟", "الفئة تُحسب من مجموع كل مشتريات العميل السابقة."),
                unsafe_allow_html=True)
    st.markdown(ui.tiers_table(loyalty.TIERS), unsafe_allow_html=True)
