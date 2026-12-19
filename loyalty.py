# -*- coding: utf-8 -*-
"""
loyalty.py - منطق برنامج ولاء العملاء وتصنيفهم

هذا الملف فيه كل الدوال، بدون أي واجهة.
الواجهة (Streamlit) موجودة في app.py وتستدعي الدوال من هنا.

هياكل البيانات المستخدمة ولماذا:
- tuple : كل عملية شراء (اسم العميل، المبلغ، التاريخ) لأنها لا تتغير بعد تسجيلها.
- list  : قائمة كل عمليات الشراء بالترتيب، لأننا نضيف عليها باستمرار.
- set   : لاستخراج العملاء الفريدين، لأن المجموعة تحذف التكرار تلقائياً.
- dict  : لربط كل عميل بمجموع مشترياته، وللفئات وحدودها ونسب الخصم.
"""

# ---------------------------------------------------------------
# الثوابت: حدود الفئات ونسب الخصم (قاموس)
# الترتيب مهم: من الأعلى إلى الأدنى
# ---------------------------------------------------------------
TIERS = {
    "ذهبي": {"min_total": 1000, "discount": 0.15},
    "فضي": {"min_total": 500, "discount": 0.10},
    "برونزي": {"min_total": 0, "discount": 0.05},
}


# كتالوج المنتجات (قاموس): اسم المنتج -> (السعر، القسم)
# الـ tuple مناسبة لأن سعر المنتج وقسمه ثابتان
PRODUCTS = {
    "قهوة مختصة": (6.5, "مشروبات"),
    "شاي أعشاب": (3.0, "مشروبات"),
    "عصير طبيعي": (4.0, "مشروبات"),
    "كرواسون": (2.5, "مخبوزات"),
    "كعكة شوكولاتة": (5.0, "مخبوزات"),
    "سماعات لاسلكية": (45.0, "إلكترونيات"),
    "شاحن سريع": (18.0, "إلكترونيات"),
    "حقيبة ظهر": (35.0, "إكسسوارات"),
    "محفظة جلد": (22.0, "إكسسوارات"),
    "دفتر ملاحظات": (4.5, "قرطاسية"),
}

# كل دينار = نقطة ولاء واحدة
POINTS_PER_DINAR = 1


# ---------------------------------------------------------------
# 1) التحقق من المدخلات
# ---------------------------------------------------------------
def validate_name(name):
    """ترجع الاسم بعد تنظيفه، أو ترفع ValueError إذا كان غير صالح."""
    if not isinstance(name, str):
        raise ValueError("يجب أن يكون اسم العميل نصاً.")
    clean = name.strip()
    if clean == "":
        raise ValueError("اسم العميل فارغ. اكتب اسم العميل.")
    if len(clean) < 2:
        raise ValueError("اسم العميل قصير جداً (حرفان على الأقل).")
    # يجب ألا يكون الاسم أرقاماً فقط
    if clean.replace(" ", "").isdigit():
        raise ValueError("اسم العميل لا يمكن أن يكون أرقاماً فقط.")
    return clean


def validate_amount(amount):
    """تحوّل المبلغ إلى رقم عشري وتتأكد إنه موجب، وإلا ترفع ValueError."""
    try:
        value = float(amount)
    except (TypeError, ValueError):
        raise ValueError("يجب أن يكون المبلغ رقماً، مثل 25 أو 12.5")
    if value <= 0:
        raise ValueError("يجب أن يكون المبلغ أكبر من صفر.")
    if value > 100000:
        raise ValueError("المبلغ كبير بشكل غير منطقي (الحد 100000).")
    return round(value, 2)


# ---------------------------------------------------------------
# 2) تسجيل المشتريات
# ---------------------------------------------------------------
def add_purchase(purchases, name, amount, date=""):
    """
    تضيف عملية شراء جديدة إلى القائمة.
    purchases: list من tuples
    ترجع الـ tuple التي أُضيفت.
    """
    clean_name = validate_name(name)
    clean_amount = validate_amount(amount)
    record = (clean_name, clean_amount, str(date))  # tuple ثابتة
    purchases.append(record)
    return record


# ---------------------------------------------------------------
# 3) التحليل
# ---------------------------------------------------------------
def get_unique_customers(purchases):
    """ترجع مجموعة (set) بأسماء العملاء بدون تكرار."""
    customers = set()
    for name, amount, date in purchases:
        customers.add(name)
    return customers


def total_per_customer(purchases):
    """ترجع قاموس: اسم العميل -> مجموع مشترياته."""
    totals = {}
    for name, amount, date in purchases:
        if name in totals:
            totals[name] += amount
        else:
            totals[name] = amount
    return totals


def count_per_customer(purchases):
    """ترجع قاموس: اسم العميل -> عدد مرات الشراء."""
    counts = {}
    for name, amount, date in purchases:
        counts[name] = counts.get(name, 0) + 1
    return counts


def classify_customer(total):
    """ترجع اسم الفئة حسب مجموع المشتريات."""
    if total < 0:
        raise ValueError("المجموع لا يمكن أن يكون سالباً.")
    if total >= TIERS["ذهبي"]["min_total"]:
        return "ذهبي"
    elif total >= TIERS["فضي"]["min_total"]:
        return "فضي"
    else:
        return "برونزي"


def get_discount(tier):
    """ترجع نسبة الخصم للفئة (مثلاً 0.15)."""
    if tier not in TIERS:
        raise ValueError("فئة غير معروفة: " + str(tier))
    return TIERS[tier]["discount"]


def amount_to_next_tier(total):
    """
    ترجع (اسم الفئة التالية، المبلغ الناقص) كـ tuple.
    إذا العميل ذهبي ترجع (None, 0).
    """
    tier = classify_customer(total)
    if tier == "برونزي":
        return ("فضي", round(TIERS["فضي"]["min_total"] - total, 2))
    elif tier == "فضي":
        return ("ذهبي", round(TIERS["ذهبي"]["min_total"] - total, 2))
    return (None, 0)


def build_report(purchases):
    """
    تبني تقرير لكل العملاء: قائمة قواميس مرتبة من الأعلى شراءً للأقل.
    """
    totals = total_per_customer(purchases)
    counts = count_per_customer(purchases)
    report = []
    for name in totals:
        total = round(totals[name], 2)
        tier = classify_customer(total)
        discount = get_discount(tier)
        next_tier, missing = amount_to_next_tier(total)
        report.append({
            "العميل": name,
            "عدد المشتريات": counts[name],
            "مجموع المشتريات": total,
            "الفئة": tier,
            "نسبة الخصم": str(int(discount * 100)) + "%",
            "الفئة التالية": next_tier if next_tier else "-",
            "المبلغ الناقص": missing,
        })
    report.sort(key=lambda row: row["مجموع المشتريات"], reverse=True)
    return report


def tier_summary(purchases):
    """ترجع قاموس: اسم الفئة -> عدد العملاء فيها."""
    summary = {tier: 0 for tier in TIERS}
    totals = total_per_customer(purchases)
    for name in totals:
        summary[classify_customer(totals[name])] += 1
    return summary


def apply_discount(purchases, name, invoice_amount):
    """
    تحسب الفاتورة الجديدة للعميل بعد الخصم حسب فئته.
    ترجع tuple: (الفئة، نسبة الخصم، قيمة الخصم، المبلغ النهائي)
    """
    clean_name = validate_name(name)
    amount = validate_amount(invoice_amount)
    totals = total_per_customer(purchases)
    total = totals.get(clean_name, 0)  # عميل جديد = برونزي
    tier = classify_customer(total)
    rate = get_discount(tier)
    discount_value = round(amount * rate, 2)
    final = round(amount - discount_value, 2)
    return (tier, rate, discount_value, final)


def points(total):
    """نقاط الولاء = مجموع المشتريات × النقاط لكل دينار (عدد صحيح)."""
    return int(total * POINTS_PER_DINAR)


def monthly_sales(purchases):
    """ترجع قاموس: الشهر (مثل 2026-01) -> مجموع المبيعات، مرتب حسب الشهر."""
    months = {}
    for name, amount, date in purchases:
        month = str(date)[:7]
        months[month] = months.get(month, 0) + amount
    return dict(sorted(months.items()))


def remove_last_purchase(purchases):
    """تحذف آخر عملية شراء وترجعها، أو ترفع ValueError إذا كانت القائمة فارغة."""
    if len(purchases) == 0:
        raise ValueError("لا توجد عمليات شراء لحذفها.")
    return purchases.pop()


# ---------------------------------------------------------------
# 3.5) سلة المشتريات
# السلة قاموس: اسم المنتج -> الكمية
# ---------------------------------------------------------------
def add_to_cart(cart, product, qty):
    """تضيف منتجاً للسلة بعد التحقق من المنتج والكمية."""
    if product not in PRODUCTS:
        raise ValueError("منتج غير موجود: " + str(product))
    try:
        qty = int(qty)
    except (TypeError, ValueError):
        raise ValueError("يجب أن تكون الكمية عدداً صحيحاً.")
    if qty < 1 or qty > 99:
        raise ValueError("يجب أن تكون الكمية بين 1 و 99.")
    cart[product] = cart.get(product, 0) + qty
    return cart


def remove_from_cart(cart, product):
    """تحذف منتجاً من السلة."""
    if product in cart:
        del cart[product]
    return cart


def cart_lines(cart):
    """ترجع قائمة tuples: (المنتج، الكمية، سعر الوحدة، المجموع)."""
    lines = []
    for product, qty in cart.items():
        price = PRODUCTS[product][0]
        lines.append((product, qty, price, round(price * qty, 2)))
    return lines


def cart_total(cart):
    """مجموع السلة قبل الخصم."""
    total = 0
    for product, qty, price, line_total in cart_lines(cart):
        total += line_total
    return round(total, 2)


def upgrade_preview(purchases, name, paid):
    """
    تتوقع أثر الشراء على فئة العميل قبل الدفع.
    paid: المبلغ الذي سيدفعه العميل (بعد الخصم).
    ترجع tuple: (الفئة الحالية، الفئة بعد الشراء، الفئة التالية بعدها، المبلغ المتبقي لها)
    """
    clean_name = validate_name(name)
    before = total_per_customer(purchases).get(clean_name, 0)
    after = before + paid
    old_tier = classify_customer(before)
    new_tier = classify_customer(after)
    next_tier, missing = amount_to_next_tier(after)
    return (old_tier, new_tier, next_tier, missing)


def checkout(purchases, cart, name, date=""):
    """
    تحسب الخصم حسب فئة العميل وتسجّل المبلغ النهائي كعملية شراء.
    ترجع tuple: (الفئة، نسبة الخصم، المجموع، قيمة الخصم، المبلغ النهائي)
    """
    if not cart:
        raise ValueError("السلة فارغة. أضف منتجات أولاً.")
    subtotal = cart_total(cart)
    tier, rate, disc, final = apply_discount(purchases, name, subtotal)
    add_purchase(purchases, name, final, date)
    cart.clear()
    return (tier, rate, subtotal, disc, final)


# ---------------------------------------------------------------
# 4) حفظ وتحميل البيانات (ملف CSV بسيط)
# ---------------------------------------------------------------
def save_purchases(purchases, path):
    """تحفظ المشتريات في ملف CSV."""
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "amount", "date"])
        for record in purchases:
            writer.writerow(record)


def load_purchases(path):
    """
    تقرأ المشتريات من ملف CSV.
    يتم تجاهل الأسطر غير الصالحة وإرجاع عددها لتنبيه المستخدم.
    ترجع tuple: (قائمة المشتريات، عدد السطور المرفوضة)
    """
    import csv
    purchases = []
    rejected = 0
    try:
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    add_purchase(purchases, row.get("name"), row.get("amount"), row.get("date", ""))
                except ValueError:
                    rejected += 1
    except FileNotFoundError:
        return ([], 0)
    return (purchases, rejected)
