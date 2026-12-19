# -*- coding: utf-8 -*-
"""
test_loyalty.py - حالات الاختبار (تنفع لجدول الاختبار في التقرير)
التشغيل:  python test_loyalty.py
"""
import loyalty

passed = 0
failed = 0


def check(title, condition):
    global passed, failed
    if condition:
        passed += 1
        print("نجح  :", title)
    else:
        failed += 1
        print("فشل  :", title)


def raises(func, *args):
    try:
        func(*args)
        return False
    except ValueError:
        return True


# بيانات تجريبية
p = []
loyalty.add_purchase(p, "أحمد", 600, "2026-01-01")
loyalty.add_purchase(p, "أحمد", 500, "2026-01-05")
loyalty.add_purchase(p, "سارة", 300, "2026-01-02")
loyalty.add_purchase(p, "سارة", 250, "2026-01-07")
loyalty.add_purchase(p, " ليث ", 40, "2026-01-03")

# 1) العملاء الفريدين (set)
check("5 عمليات و 3 عملاء فريدين", len(p) == 5 and loyalty.get_unique_customers(p) == {"أحمد", "سارة", "ليث"})

# 2) المجموع لكل عميل (dict)
t = loyalty.total_per_customer(p)
check("مجموع أحمد = 1100", t["أحمد"] == 1100)

# 3) التصنيف وحدود الفئات
check("1100 -> ذهبي", loyalty.classify_customer(1100) == "ذهبي")
check("1000 بالضبط -> ذهبي", loyalty.classify_customer(1000) == "ذهبي")
check("999.99 -> فضي", loyalty.classify_customer(999.99) == "فضي")
check("500 بالضبط -> فضي", loyalty.classify_customer(500) == "فضي")
check("40 -> برونزي", loyalty.classify_customer(40) == "برونزي")

# 4) الخصم
check("فاتورة 200 لأحمد (ذهبي) = 170", loyalty.apply_discount(p, "أحمد", 200)[3] == 170)
check("فاتورة 100 لسارة (فضي) = 90", loyalty.apply_discount(p, "سارة", 100)[3] == 90)
check("عميل جديد يأخذ برونزي 5%", loyalty.apply_discount(p, "خالد", 100)[0] == "برونزي")

# 5) الفئة التالية
check("ليث ناقصه 460 للفضي", loyalty.amount_to_next_tier(40) == ("فضي", 460))
check("الذهبي ما إله فئة تالية", loyalty.amount_to_next_tier(1500) == (None, 0))

# 6) مدخلات خاطئة (try/except)
check("اسم فارغ مرفوض", raises(loyalty.validate_name, "   "))
check("اسم أرقام فقط مرفوض", raises(loyalty.validate_name, "123"))
check("مبلغ نصي مرفوض", raises(loyalty.validate_amount, "abc"))
check("مبلغ سالب مرفوض", raises(loyalty.validate_amount, -5))
check("مبلغ صفر مرفوض", raises(loyalty.validate_amount, 0))
check("فئة غير معروفة مرفوضة", raises(loyalty.get_discount, "ماسي"))

# 7) التقرير مرتب
r = loyalty.build_report(p)
check("التقرير يبدأ بالأعلى شراءً (أحمد)", r[0]["العميل"] == "أحمد")

# 8) السلة والدفع
cart = {}
loyalty.add_to_cart(cart, "كرواسون", 2)
loyalty.add_to_cart(cart, "كرواسون", 2)
loyalty.add_to_cart(cart, "حقيبة ظهر", 1)
check("السلة تجمع الكمية لنفس المنتج", cart["كرواسون"] == 4)
check("مجموع السلة = 4×2.5 + 35 = 45", loyalty.cart_total(cart) == 45)
check("منتج غير موجود مرفوض", raises(loyalty.add_to_cart, cart, "سيارة", 1))
check("كمية صفر مرفوضة", raises(loyalty.add_to_cart, cart, "كرواسون", 0))
check("كمية نصية مرفوضة", raises(loyalty.add_to_cart, cart, "كرواسون", "x"))
before = len(p)
res = loyalty.checkout(p, cart, "سارة")
check("الدفع لسارة (فضي): 45 - 10% = 40.5", res[4] == 40.5)
check("الدفع يسجّل عملية ويفرّغ السلة", len(p) == before + 1 and cart == {})
check("دفع بسلة فاضية مرفوض", raises(loyalty.checkout, p, {}, "سارة"))

# 9) النقاط والأشهر والتراجع
check("1100 دينار = 1100 نقطة", loyalty.points(1100) == 1100)
check("مبيعات شهر 2026-01 محسوبة", loyalty.monthly_sales(p)["2026-01"] == 1690)
last = loyalty.remove_last_purchase(p)
check("التراجع يحذف آخر عملية", last[0] == "سارة" and len(p) == before)
check("التراجع على قائمة فاضية مرفوض", raises(loyalty.remove_last_purchase, []))

# 10) توقع الترقية قبل الدفع (صفحة الدفع)
q = []
loyalty.add_purchase(q, "سارة أحمد خليل", 450)
check("سارة (450) تشتري بـ 60 -> ترتقي من برونزي إلى فضي",
      loyalty.upgrade_preview(q, "سارة أحمد خليل", 60)[:2] == ("برونزي", "فضي"))
check("بعد الترقية يتبقى 490 للذهبي",
      loyalty.upgrade_preview(q, "سارة أحمد خليل", 60)[2:] == ("ذهبي", 490))
check("شراء صغير لا يغيّر الفئة",
      loyalty.upgrade_preview(q, "سارة أحمد خليل", 10)[:2] == ("برونزي", "برونزي"))
check("عميل جديد يبدأ برونزي", loyalty.upgrade_preview(q, "منى", 20)[0] == "برونزي")
check("توقع باسم فارغ مرفوض", raises(loyalty.upgrade_preview, q, "", 20))

print()
print(f"النتيجة: {passed} نجح، {failed} فشل")
