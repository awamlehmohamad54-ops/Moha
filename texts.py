# -*- coding: utf-8 -*-
"""
texts.py - كل نصوص الواجهة بالعربية الفصحى والإنجليزية (قاموس داخل قاموس).
t("key") تُرجع النص باللغة المختارة.
"""

TEXTS = {
    "ar": {
        "title": "برنامج ولاء العملاء",
        "tagline": "كل عملية شراء تقرّب العميل من فئة أعلى وخصم أكبر.",
        "lang": "English",
        "customers": "عميل فريد", "ops": "عملية شراء", "sales": "إجمالي المبيعات",
        "tab_shop": "المتجر", "tab_add": "تسجيل سريع", "tab_card": "بطاقة العميل",
        "tab_report": "التقارير", "tab_invoice": "حاسبة الخصم", "tab_tiers": "الفئات",
        # المتجر
        "shop_title": "اختر المنتجات", "shop_sub": "أضف المنتجات إلى السلة، ويُحسب الخصم حسب فئة العميل.",
        "category": "القسم", "all": "الكل", "qty": "الكمية", "add_cart": "أضف إلى السلة",
        "cart": "السلة", "cart_empty": "السلة فارغة. اختر منتجات من القائمة.",
        "remove": "حذف", "customer_name": "اسم العميل", "clear_cart": "إفراغ السلة",
        "subtotal": "المجموع", "discount": "خصم الولاء", "final": "المبلغ النهائي",
        "added": "تمت إضافة {q} × {p} إلى السلة.",
        "items": "عدد القطع", "product": "المنتج", "price": "السعر", "line": "الإجمالي", "to_checkout": "المتابعة إلى الدفع",
        # صفحة الدفع
        "checkout_title": "الدفع", "checkout_sub": "راجع طلبك، واختر العميل وطريقة الدفع، ثم أكّد.",
        "order": "ملخص الطلب", "method": "طريقة الدفع", "cash": "نقداً", "card": "بطاقة بنكية",
        "back": "العودة إلى السلة", "confirm": "تأكيد الدفع",
        "this_customer": "العميل",
        "up_will": "بعد هذا الشراء سيرتقي {n} من الفئة {o} إلى الفئة {t}، ويحصل على خصم {p}% في المشتريات القادمة.",
        "up_left": "بعد هذا الشراء يتبقى {m} دينار ليصل {n} إلى الفئة {t} ويحصل على خصم {p}%.",
        "up_top": "{n} في أعلى فئة، ويحصل على أكبر خصم.",
        "paid": "تم الدفع بنجاح ({w}). دفع {n} مبلغ {f} دينار بعد خصم {r}%.",
        "paid_up": " تهانينا! ارتقى إلى الفئة {t}.",
        # التسجيل
        "add_title": "تسجيل سريع لعملية شراء", "add_sub": "عندما يكون المبلغ معروفاً دون اختيار منتجات.",
        "amount": "المبلغ بالدينار", "date": "التاريخ", "save": "تسجيل الشراء",
        "ph_name": "مثال: سارة أحمد خليل", "ph_amount": "مثال: 120 أو 45.5",
        "saved": "تم تسجيل شراء {n} بمبلغ {a} دينار.",
        "upgraded": " تهانينا! ارتقى {n} من الفئة {o} إلى الفئة {t}.",
        "recent": "آخر العمليات", "undo": "التراجع عن آخر عملية",
        "undone": "تم حذف آخر عملية ({n}، {a} دينار).",
        "no_data": "لا توجد مشتريات بعد. ابدأ من المتجر أو التسجيل السريع.",
        # البطاقة
        "card_title": "بطاقة العميل", "card_sub": "اختر عميلاً لعرض فئته وخصمه ونقاطه.",
        "customer": "العميل", "search": "ابحث عن عميل", "total": "مجموع المشتريات", "count": "عدد المشتريات",
        "points": "نقاط الولاء", "off": "خصم", "to_next": "يتبقى {m} دينار للوصول إلى الفئة {t}.",
        "top": "وصل إلى أعلى فئة.", "history": "سجل المشتريات", "no_match": "لا يوجد عميل بهذا الاسم.",
        # التقارير
        "report_title": "تقرير العملاء", "by_customer": "مجموع كل عميل", "by_month": "المبيعات حسب الشهر",
        "filter": "عرض فئة", "download": "تحميل البيانات (CSV)", "none_in_tier": "لا يوجد عملاء في هذه الفئة حالياً.",
        "col_customer": "العميل", "col_count": "عدد المشتريات", "col_total": "مجموع المشتريات",
        "col_tier": "الفئة", "col_disc": "نسبة الخصم", "col_next": "الفئة التالية", "col_missing": "المبلغ المتبقي",
        "col_points": "النقاط", "col_amount": "المبلغ (د.أ)", "col_date": "التاريخ", "month": "الشهر",
        # الحاسبة
        "inv_title": "حاسبة خصم الولاء", "inv_sub": "يحصل العميل الجديد على خصم الفئة البرونزية.",
        "new_customer": "إضافة عميل جديد", "new_name": "اسم العميل الجديد (الاسم الثلاثي)",
        "inv_amount": "قيمة الفاتورة بالدينار",
        "calc": "احسب الخصم", "inv_hint": "تظهر الفاتورة هنا بعد حساب الخصم.", "tier": "الفئة",
        "bill": "قيمة الفاتورة",
        # الفئات
        "tiers_title": "كيف نصنّف العملاء؟", "tiers_sub": "تُحسب الفئة من مجموع مشتريات العميل.",
        "from_first": "من أول عملية شراء", "from_total": "مجموع مشتريات {m} دينار أو أكثر",
        "cur": "د.أ", "bad_rows": "تم تجاهل {n} سطر غير صالح في ملف البيانات.",
        "save_error": "تعذّر حفظ الملف. تأكد أنه غير مفتوح في برنامج آخر.",
    },
    "en": {
        "title": "Customer Loyalty Program",
        "tagline": "Every purchase moves a customer closer to a higher tier and a bigger discount.",
        "lang": "العربية",
        "customers": "unique customers", "ops": "purchases", "sales": "total sales",
        "tab_shop": "Shop", "tab_add": "Quick entry", "tab_card": "Customer card",
        "tab_report": "Reports", "tab_invoice": "Discount calculator", "tab_tiers": "Tiers",
        "shop_title": "Choose products", "shop_sub": "Add products to the cart; the discount follows the customer's tier.",
        "category": "Category", "all": "All", "qty": "Quantity", "add_cart": "Add to cart",
        "cart": "Cart", "cart_empty": "The cart is empty. Pick products from the list.",
        "remove": "Delete", "customer_name": "Customer name", "clear_cart": "Empty cart",
        "subtotal": "Subtotal", "discount": "Loyalty discount", "final": "Total to pay",
        "added": "Added {q} × {p} to the cart.",
        "items": "Items", "product": "Product", "price": "Price", "line": "Line total", "to_checkout": "Proceed to payment",
        "checkout_title": "Payment", "checkout_sub": "Review the order, choose the customer and payment method, then confirm.",
        "order": "Order summary", "method": "Payment method", "cash": "Cash", "card": "Bank card",
        "back": "Back to cart", "confirm": "Confirm payment",
        "this_customer": "The customer",
        "up_will": "After this purchase, {n} moves up from {o} to {t} and gets {p}% off future purchases.",
        "up_left": "After this purchase, {n} needs {m} JOD more to reach {t} and {p}% off.",
        "up_top": "{n} is at the top tier with the biggest discount.",
        "paid": "Payment successful ({w}). {n} paid {f} JOD after a {r}% discount.",
        "paid_up": " Congratulations! Moved up to {t}.",
        "add_title": "Quick purchase entry", "add_sub": "When you already know the amount.",
        "amount": "Amount (JOD)", "date": "Date", "save": "Save purchase",
        "ph_name": "e.g. Sara Ahmad Khalil", "ph_amount": "e.g. 120 or 45.5",
        "saved": "Saved a {a} JOD purchase for {n}.",
        "upgraded": " Congratulations! {n} moved up from {o} to {t}.",
        "recent": "Recent purchases", "undo": "Undo last purchase", "undone": "Deleted the last purchase ({n}, {a} JOD).",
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
        "new_customer": "Add new customer", "new_name": "New customer's full name",
        "inv_amount": "Bill amount (JOD)",
        "calc": "Calculate discount", "inv_hint": "The bill appears here after you calculate.", "tier": "Tier",
        "bill": "Bill amount",
        "tiers_title": "How customers are ranked", "tiers_sub": "The tier comes from the customer's total spending.",
        "from_first": "From the first purchase", "from_total": "Total spending of {m} JOD or more",
        "cur": "JOD", "bad_rows": "Skipped {n} invalid rows in the data file.",
        "save_error": "Could not save the file. Make sure it is not open in another program.",
    },
}

# أسماء الفئات والأقسام والمنتجات بالإنجليزية (المنطق يستخدم الأسماء العربية)
EN_NAMES = {
    "ذهبي": "Gold", "فضي": "Silver", "برونزي": "Bronze",
    "مشروبات": "Drinks", "مخبوزات": "Bakery", "إلكترونيات": "Electronics",
    "إكسسوارات": "Accessories", "قرطاسية": "Stationery",
    "قهوة مختصة": "Specialty coffee", "شاي أعشاب": "Herbal tea", "عصير طبيعي": "Fresh juice",
    "كرواسون": "Croissant", "كعكة شوكولاتة": "Chocolate cake", "سماعات لاسلكية": "Wireless earbuds",
    "شاحن سريع": "Fast charger", "حقيبة ظهر": "Backpack", "محفظة جلد": "Leather wallet",
    "دفتر ملاحظات": "Notebook",
}

# رسائل الأخطاء من loyalty.py بالإنجليزية
EN_ERRORS = {
    "يجب أن يكون اسم العميل نصاً.": "The customer name must be text.",
    "اسم العميل فارغ. اكتب اسم العميل.": "The customer name is empty. Type a name.",
    "اسم العميل قصير جداً (حرفان على الأقل).": "The name is too short (at least 2 letters).",
    "اسم العميل لا يمكن أن يكون أرقاماً فقط.": "The name can't be only numbers.",
    "يجب أن يكون المبلغ رقماً، مثل 25 أو 12.5": "The amount must be a number, like 25 or 12.5",
    "يجب أن يكون المبلغ أكبر من صفر.": "The amount must be greater than zero.",
    "المبلغ كبير بشكل غير منطقي (الحد 100000).": "The amount is unrealistically large (max 100000).",
    "يجب أن تكون الكمية عدداً صحيحاً.": "The quantity must be a whole number.",
    "يجب أن تكون الكمية بين 1 و 99.": "The quantity must be between 1 and 99.",
    "السلة فارغة. أضف منتجات أولاً.": "The cart is empty. Add products first.",
    "لا توجد عمليات شراء لحذفها.": "There are no purchases to delete.",
}


def make_t(lang):
    """تُرجع دالة t(key, **values) للغة المختارة."""
    def t(key, **values):
        text = TEXTS[lang][key]
        return text.format(**values) if values else text
    return t


def name(word, lang):
    """تترجم اسم فئة أو قسم أو منتج إذا كانت اللغة إنجليزية."""
    return EN_NAMES.get(word, word) if lang == "en" else word


def error(msg, lang):
    """تترجم رسالة الخطأ إذا كانت اللغة إنجليزية."""
    return EN_ERRORS.get(msg, msg) if lang == "en" else msg
