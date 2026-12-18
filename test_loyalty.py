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

print()
print(f"النتيجة: {passed} نجح، {failed} فشل")
