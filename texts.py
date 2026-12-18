# -*- coding: utf-8 -*-
"""
texts.py - كل نصوص الواجهة بالعربي والإنجليزي (قاموس داخل قاموس).
t("key") بترجع النص باللغة المختارة.
"""

TEXTS = {
    "ar": {
        "title": "برنامج ولاء العملاء",
        "tagline": "كل شراء بيقرّب العميل من فئة أعلى وخصم أكبر.",
        "lang": "English",
        "customers": "عميل فريد", "ops": "عملية شراء", "sales": "إجمالي المبيعات",
        "tab_shop": "المتجر", "tab_add": "تسجيل سريع", "tab_card": "بطاقة العميل",
        "tab_report": "التقارير", "tab_invoice": "حاسبة الخصم", "tab_tiers": "الفئات",
        # المتجر
        "shop_title": "اختر المنتجات", "shop_sub": "ضيف للسلة، والخصم بينحسب حسب فئة العميل.",
        "category": "القسم", "all": "الكل", "qty": "الكمية", "add_cart": "أضف للسلة",
        "cart": "السلة", "cart_empty": "السلة فاضية. اختر منتجات من القائمة.",
        "remove": "شيل", "customer_name": "اسم العميل", "pay": "إتمام الشراء",
        "subtotal": "المجموع", "discount": "خصم الولاء", "final": "المبلغ النهائي",
        "added": "انضاف {q} × {p} للسلة.", "paid": "تم الشراء لـ {n}: دفع {f} دينار بعد خصم {r}%.",
        "price": "السعر", "line": "الإجمالي", "product": "المنتج", "clear_cart": "تفريغ السلة",
        # التسجيل
        "add_title": "تسجيل سريع لعملية شراء", "add_sub": "إذا عندك المبلغ جاهز بدون اختيار منتجات.",
        "amount": "المبلغ بالدينار", "date": "التاريخ", "save": "تسجيل الشراء",
        "ph_name": "مثال: سارة", "ph_amount": "مثال: 120 أو 45.5",
        "saved": "تم تسجيل شراء {n} بمبلغ {a} دينار.",
        "upgraded": " مبروك! {n} ترقّى من {o} إلى {t}.",
        "recent": "آخر العمليات", "undo": "تراجع عن آخر عملية", "undone": "انحذفت آخر عملية ({n}، {a} دينار).",
        "no_data": "ما في مشتريات لسا. ابدأ من المتجر أو التسجيل السريع.",
        # البطاقة
        "card_title": "بطاقة العميل", "card_sub": "اختر عميلاً لتشوف فئته وخصمه ونقاطه.",
        "customer": "العميل", "search": "ابحث عن عميل", "total": "مجموع المشتريات", "count": "عدد المشتريات",
        "points": "نقاط الولاء", "off": "خصم", "to_next": "ناقصه {m} دينار حتى يصير {t}.",
        "top": "وصل لأعلى فئة.", "history": "سجل مشترياته", "no_match": "ما في عميل بهالاسم.",
        # التقارير
        "report_title": "تقرير العملاء", "by_customer": "مجموع كل عميل", "by_month": "المبيعات حسب الشهر",
        "filter": "عرض فئة", "download": "تحميل البيانات CSV", "none_in_tier": "ما في عملاء بهاي الفئة حالياً.",
        "col_customer": "العميل", "col_count": "عدد المشتريات", "col_total": "مجموع المشتريات",
        "col_tier": "الفئة", "col_disc": "نسبة الخصم", "col_next": "الفئة التالية", "col_missing": "المبلغ الناقص",
        "col_points": "النقاط", "col_amount": "المبلغ (د.أ)", "col_date": "التاريخ", "month": "الشهر",
        # الحاسبة
        "inv_title": "حاسبة خصم الولاء", "inv_sub": "العميل الجديد بياخذ خصم البرونزي.",
        "new_customer": "عميل جديد", "new_name": "اسم العميل الجديد", "inv_amount": "قيمة الفاتورة بالدينار",
        "calc": "احسب الخصم", "inv_hint": "الفاتورة بتظهر هون بعد ما تحسب الخصم.", "tier": "الفئة",
        "bill": "قيمة الفاتورة",
        # الفئات
        "tiers_title": "كيف نصنّف العملاء؟", "tiers_sub": "الفئة تُحسب من مجموع كل مشتريات العميل.",
        "from_first": "من أول عملية شراء", "from_total": "مجموع مشتريات {m} دينار أو أكثر",
        "cur": "د.أ", "bad_rows": "تم تجاهل {n} سطر غير صالح في ملف البيانات.",
        "save_error": "تعذّر حفظ الملف. تأكد إن الملف مش مفتوح ببرنامج ثاني.",
    },
    "en": {
        "title": "Customer Loyalty Program",
        "tagline": "Every purchase moves a customer closer to a higher tier and a bigger discount.",
        "lang": "العربية",
        "customers": "unique customers", "ops": "purchases", "sales": "total sales",
        "tab_shop": "Shop", "tab_add": "Quick entry", "tab_card": "Customer card",
        "tab_report": "Reports", "tab_invoice": "Discount calculator", "tab_tiers": "Tiers",
        "shop_title": "Choose products", "shop_sub": "Add to the cart; the discount follows the customer's tier.",
        "category": "Category", "all": "All", "qty": "Quantity", "add_cart": "Add to cart",
        "cart": "Cart", "cart_empty": "The cart is empty. Pick products from the list.",
        "remove": "Remove", "customer_name": "Customer name", "pay": "Complete purchase",
        "subtotal": "Subtotal", "discount": "Loyalty discount", "final": "Total to pay",
        "added": "Added {q} × {p} to the cart.", "paid": "Purchase saved for {n}: paid {f} JOD after a {r}% discount.",
        "price": "Price", "line": "Line total", "product": "Product", "clear_cart": "Empty cart",
        "add_title": "Quick purchase entry", "add_sub": "When you already know the amount.",
        "amount": "Amount (JOD)", "date": "Date", "save": "Save purchase",
        "ph_name": "e.g. Sara", "ph_amount": "e.g. 120 or 45.5",
        "saved": "Saved a {a} JOD purchase for {n}.",
        "upgraded": " Congratulations! {n} moved up from {o} to {t}.",
        "recent": "Recent purchases", "undo": "Undo last purchase", "undone": "Removed the last purchase ({n}, {a} JOD).",
        "no_data": "No purchases yet. Start from the shop or quick entry.",
        "card_title": "Customer card", "card_sub": "Pick a customer to see their tier, discount and points.",
        "customer": "Customer", "search": "Search customers", "total": "Total spent", "count": "Purchases",
        "points": "Loyalty points", "off": "off", "to_next": "{m} JOD more to reach {t}.",
        "top": "Already at the top tier.", "history": "Purchase history", "no_match": "No customer with that name.",
        "report_title": "Customer report", "by_customer": "Total per customer", "by_month": "Sales by month",
        "filter": "Show tier", "download": "Download data (CSV)", "none_in_tier": "No customers in this tier yet.",
        "col_customer": "Customer", "col_count": "Purchases", "col_total": "Total spent",
        "col_tier": "Tier", "col_disc": "Discount", "col_next": "Next tier", "col_missing": "Amount to next",
        "col_points": "Points", "col_amount": "Amount (JOD)", "col_date": "Date", "month": "Month",
        "inv_title": "Loyalty discount calculator", "inv_sub": "New customers get the Bronze discount.",
        "new_customer": "New customer", "new_name": "New customer's name", "inv_amount": "Bill amount (JOD)",
        "calc": "Calculate discount", "inv_hint": "The bill appears here after you calculate.", "tier": "Tier",
        "bill": "Bill amount",
        "tiers_title": "How customers are ranked", "tiers_sub": "The tier comes from the customer's total spending.",
        "from_first": "From the first purchase", "from_total": "Total spending of {m} JOD or more",
        "cur": "JOD", "bad_rows": "Skipped {n} invalid rows in the data file.",
        "save_error": "Could not save the file. Make sure it is not open in another program.",
    },
}

# أسماء الفئات والأقسام والمنتجات بالإنجليزي (المنطق بيستخدم الأسماء العربية)
EN_NAMES = {
    "ذهبي": "Gold", "فضي": "Silver", "برونزي": "Bronze",
    "مشروبات": "Drinks", "مخبوزات": "Bakery", "إلكترونيات": "Electronics",
    "إكسسوارات": "Accessories", "قرطاسية": "Stationery",
    "قهوة مختصة": "Specialty coffee", "شاي أعشاب": "Herbal tea", "عصير طبيعي": "Fresh juice",
    "كرواسون": "Croissant", "كعكة شوكولاتة": "Chocolate cake", "سماعات لاسلكية": "Wireless earbuds",
    "شاحن سريع": "Fast charger", "حقيبة ظهر": "Backpack", "محفظة جلد": "Leather wallet",
    "دفتر ملاحظات": "Notebook",
}

# رسائل الأخطاء من loyalty.py بالإنجليزي
EN_ERRORS = {
    "اسم العميل لازم يكون نص.": "The customer name must be text.",
    "اسم العميل فارغ. اكتب اسم العميل.": "The customer name is empty. Type a name.",
    "اسم العميل قصير جداً (حرفين على الأقل).": "The name is too short (at least 2 letters).",
    "اسم العميل لا يمكن أن يكون أرقاماً فقط.": "The name can't be only numbers.",
    "المبلغ لازم يكون رقم، مثل 25 أو 12.5": "The amount must be a number, like 25 or 12.5",
    "المبلغ لازم يكون أكبر من صفر.": "The amount must be greater than zero.",
    "المبلغ كبير بشكل غير منطقي (الحد 100000).": "The amount is unrealistically large (max 100000).",
    "الكمية لازم تكون رقم صحيح.": "The quantity must be a whole number.",
    "الكمية لازم تكون بين 1 و 99.": "The quantity must be between 1 and 99.",
    "السلة فاضية. ضيف منتجات أولاً.": "The cart is empty. Add products first.",
    "ما في عمليات شراء لحذفها.": "There are no purchases to remove.",
}


def make_t(lang):
    """ترجع دالة t(key, **values) للغة المختارة."""
    def t(key, **values):
        text = TEXTS[lang][key]
        return text.format(**values) if values else text
    return t


def name(word, lang):
    """تترجم اسم فئة أو قسم أو منتج إذا اللغة إنجليزي."""
    return EN_NAMES.get(word, word) if lang == "en" else word


def error(msg, lang):
    """تترجم رسالة الخطأ إذا اللغة إنجليزي."""
    return EN_ERRORS.get(msg, msg) if lang == "en" else msg
