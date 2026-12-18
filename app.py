# -*- coding: utf-8 -*-
"""
app.py - واجهة Streamlit لبرنامج ولاء العملاء
التشغيل:  streamlit run app.py
"""
import datetime
import os

import streamlit as st

import loyalty

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "purchases.csv")

st.set_page_config(page_title="برنامج ولاء العملاء", page_icon="🏷️", layout="wide")

# اتجاه الصفحة من اليمين لليسار
st.markdown(
    """
    <style>
    .stApp, .stMarkdown, .stTextInput, .stNumberInput, .stSelectbox { direction: rtl; text-align: right; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# تحميل البيانات مرة واحدة عند فتح التطبيق
# ---------------------------------------------------------------
if "purchases" not in st.session_state:
    data, bad_rows = loyalty.load_purchases(DATA_FILE)
    st.session_state.purchases = data
    if bad_rows > 0:
        st.warning(f"تم تجاهل {bad_rows} سطر غير صالح في ملف البيانات.")

purchases = st.session_state.purchases

st.title("برنامج ولاء العملاء وتصنيفهم")
st.caption("سجّل مشتريات العملاء، واعرف فئة كل عميل (ذهبي، فضي، برونزي) والخصم المناسب له.")

tab_add, tab_report, tab_invoice, tab_tiers = st.tabs(
    ["تسجيل شراء", "تقرير العملاء", "حساب فاتورة بخصم", "الفئات والخصومات"]
)

# ---------------------------------------------------------------
# تبويب 1: تسجيل عملية شراء
# ---------------------------------------------------------------
with tab_add:
    st.subheader("تسجيل عملية شراء جديدة")
    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("اسم العميل")
        amount = st.text_input("المبلغ (دينار)")
        date = st.date_input("التاريخ", value=datetime.date.today())
        submitted = st.form_submit_button("تسجيل الشراء")

    if submitted:
        try:
            record = loyalty.add_purchase(purchases, name, amount, date)
            loyalty.save_purchases(purchases, DATA_FILE)
            st.success(f"تم تسجيل شراء {record[0]} بمبلغ {record[1]} دينار.")
        except ValueError as e:
            st.error(str(e))
        except OSError:
            st.error("تعذّر حفظ الملف. تأكد إن الملف مش مفتوح ببرنامج ثاني.")

    if purchases:
        st.write("آخر العمليات:")
        last = list(reversed(purchases[-10:]))
        st.table([{"العميل": n, "المبلغ": f"{a:g}", "التاريخ": d} for n, a, d in last])
    else:
        st.info("ما في مشتريات لسا. ابدأ بتسجيل أول عملية شراء.")

# ---------------------------------------------------------------
# تبويب 2: تقرير العملاء
# ---------------------------------------------------------------
with tab_report:
    st.subheader("تقرير العملاء")
    if not purchases:
        st.info("سجّل مشتريات أولاً حتى يظهر التقرير.")
    else:
        unique = loyalty.get_unique_customers(purchases)
        summary = loyalty.tier_summary(purchases)
        total_sales = sum(a for _, a, _ in purchases)

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("عدد العملاء الفريدين", len(unique))
        c2.metric("عدد العمليات", len(purchases))
        c3.metric("ذهبي", summary["ذهبي"])
        c4.metric("فضي", summary["فضي"])
        c5.metric("برونزي", summary["برونزي"])
        st.write(f"إجمالي المبيعات: **{round(total_sales, 2)} دينار**")

        report = loyalty.build_report(purchases)
        tier_filter = st.selectbox("عرض فئة", ["الكل"] + list(loyalty.TIERS.keys()))
        if tier_filter != "الكل":
            report = [row for row in report if row["الفئة"] == tier_filter]
        st.dataframe(report, use_container_width=True, hide_index=True)

        st.download_button(
            "تحميل البيانات CSV",
            data=open(DATA_FILE, "rb").read() if os.path.exists(DATA_FILE) else b"",
            file_name="purchases.csv",
            mime="text/csv",
        )

# ---------------------------------------------------------------
# تبويب 3: حساب فاتورة بخصم
# ---------------------------------------------------------------
with tab_invoice:
    st.subheader("احسب فاتورة جديدة مع خصم الولاء")
    customers = sorted(loyalty.get_unique_customers(purchases))
    choice = st.selectbox("اختر عميلاً موجوداً أو اكتب اسماً جديداً", ["(عميل جديد)"] + customers)
    new_name = ""
    if choice == "(عميل جديد)":
        new_name = st.text_input("اسم العميل الجديد", key="inv_name")
    inv_amount = st.text_input("قيمة الفاتورة (دينار)", key="inv_amount")

    if st.button("احسب الخصم"):
        target = new_name if choice == "(عميل جديد)" else choice
        try:
            tier, rate, disc, final = loyalty.apply_discount(purchases, target, inv_amount)
            st.success(f"الفئة: {tier} — الخصم {int(rate * 100)}%")
            col1, col2 = st.columns(2)
            col1.metric("قيمة الخصم", f"{disc} دينار")
            col2.metric("المبلغ النهائي", f"{final} دينار")
            total = loyalty.total_per_customer(purchases).get(target.strip(), 0)
            nxt, missing = loyalty.amount_to_next_tier(total)
            if nxt:
                st.info(f"ناقصه {missing} دينار حتى يصير {nxt}.")
        except ValueError as e:
            st.error(str(e))

# ---------------------------------------------------------------
# تبويب 4: شرح الفئات
# ---------------------------------------------------------------
with tab_tiers:
    st.subheader("كيف نصنّف العملاء؟")
    st.table([
        {"الفئة": t, "الحد الأدنى للمشتريات": v["min_total"], "الخصم": f"{int(v['discount'] * 100)}%"}
        for t, v in loyalty.TIERS.items()
    ])
    st.write("الفئة تُحسب من مجموع كل مشتريات العميل السابقة.")
