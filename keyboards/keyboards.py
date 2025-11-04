from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# ==============================
# 🏠 القائمة الرئيسية
# ==============================
def get_main_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🏫 ماهي Zero Drawdown", callback_data="academy")],
            [InlineKeyboardButton(text="💎 قناة VIP Signals Zero Drawdown", callback_data="vip")],
            [InlineKeyboardButton(text="💳 طرق الدفع والاشتراك", callback_data="payment")],
            [InlineKeyboardButton(text="📈 الإحصائيات والأداء", callback_data="stats")],
            [InlineKeyboardButton(text="✨ خدماتنا وميزتنا", callback_data="services")],
            [InlineKeyboardButton(text="📚 الكورسات التعليمية", callback_data="courses")],
            [InlineKeyboardButton(text="❓ الأسئلة الشائعة", callback_data="faqs")],
            [InlineKeyboardButton(text="🛠 الدعم الفني", callback_data="support")],
            [InlineKeyboardButton(text="🔒 توثيق الحساب", callback_data="verify")],
        ]
    )

# ==============================
# 🔙 أزرار العودة
# ==============================
def back_to_main_only():
    """زر العودة للقائمة الرئيسية فقط"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

def back_to_courses_keyboard():
    """زر العودة لقائمة الكورسات + الرئيسية"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى قائمة الكورسات", callback_data="back_to_courses")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

def back_to_faq_keyboard():
    """زر العودة لقائمة الأسئلة + الرئيسية"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى الأسئلة الشائعة", callback_data="back_to_faq")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

def back_to_courses_only():
    """زر العودة للكورسات فقط (للتشغيل الداخلي)"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى الكورسات", callback_data="courses")]
        ]
    )

def back_to_faq_only():
    """زر العودة للأسئلة فقط (للتشغيل الداخلي)"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى الأسئلة", callback_data="faqs")]
        ]
    )

# ==============================
# 💰 أزرار طرق الدفع والاشتراك
# ==============================
def payment_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💵 اشتراك شهري 50$", url="https://t.me/MaenZahra")],
            [InlineKeyboardButton(text="💳 تواصل لتأكيد الدفع", url="https://t.me/abomarwazd")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

# ==============================
# 📚 أزرار الكورسات التعليمية (القائمة الفرعية)
# ==============================
def courses_submenu():
    """القائمة الفرعية للكورسات"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📖 نبذة عن الكوتش معن", callback_data="course_intro")],
            [InlineKeyboardButton(text="🎓 حول الكورسات", callback_data="course_details")],
            [InlineKeyboardButton(text="📌 شروط الانضمام", callback_data="course_conditions")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

# ==============================
# ❓ أزرار الأسئلة الشائعة (FAQ) - النسخة المحسنة
# ==============================
def faq_keyboard(faq_list):
    """أزرار الأسئلة الشائعة - نسخة محسنة"""
    if not faq_list or len(faq_list) == 0:
        return back_to_main_only()
    
    keyboard_buttons = []
    
    # أضف أزرار الأسئلة (حد أقصى 10 أسئلة للوضوح)
    for idx, faq in enumerate(faq_list[:10]):
        button_text = faq["q"]
        # اختصر النص إذا كان طويلاً مع الحفاظ على المعنى
        if len(button_text) > 35:
            button_text = button_text[:35] + "..."
        keyboard_buttons.append([
            InlineKeyboardButton(text=button_text, callback_data=f"faq_{idx}")
        ])
    
    # أضف زر العودة
    keyboard_buttons.append([
        InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")
    ])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)

# ==============================
# 🆘 أزرار الدعم الفني
# ==============================
def support_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📞 التواصل المباشر", url="https://wa.me/9631553048154")],
            [InlineKeyboardButton(text="📧 البريد الإلكتروني", url="mailto:MaenZahra@gmail.com")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )

# ==============================
# 🔐 أزرار التوثيق
# ==============================
def verification_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🛡️ مقدم الخدمة 1", url="https://wa.me/9631553048154")],
            [InlineKeyboardButton(text="🔐 مقدم الخدمة 2", url="https://wa.me/963980980197")],
            [InlineKeyboardButton(text="⚡ مقدم الخدمة 3", url="https://wa.me/963995459829")],
            [InlineKeyboardButton(text="👩‍💼 مقدم الخدمة 4", url="https://wa.me/963945470587")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ]
    )