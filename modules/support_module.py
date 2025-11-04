from aiogram import types
from keyboards.keyboards import support_keyboard, back_to_main_only

SUPPORT_TEXT = (
    "📞 <b>مركز الدعم والاتصال</b> 📞\n\n"
    
    "👨‍💼 <u>فريق الدعم المتخصص:</u>\n"
    "نحن هنا لمساعدتك في أي استفسار أو مشكلة تواجهك\n\n"
    
    "🎯 <u>مجالات الدعم المتاحة:</u>\n"
    "• 📊 استفسارات فنية وتداولية\n"
    "• 💳 مشاكل الدفع والاشتراكات\n"
    "• 🎓 استشارات تعليمية وإرشادية\n"
    "• 🔧 مشاكل تقنية في المنصات\n"
    "• 📝 شكاوى ومقترحات\n\n"
    
    "🕒 <u>أوقات الدعم:</u>\n"
    "• ⏰ <b>الدعم الفوري:</b> 24/7 عبر واتساب\n"
    "• 📅 <b>الدعم المميز:</b> 8:00 - 22:00 يومياً\n"
    "• 🚀 <b>رد فوري:</b> خلال 15 دقيقة كحد أقصى\n\n"
    
    "👥 <u>للتواصل المباشر مع الفريق:</u>\n"
    "• 🏆 <b>الكوتش معن زهرة</b>\n"
    "   📱 واتساب: <code>009634081485</code>\n"
    "   ✈️ تليجرام: @MaenZahra\n\n"
    "• 💼 <b>الكوتش علي ابراهيم</b>\n"
    "   ✈️ تليجرام: @abomarwazd\n\n"
    "• 👩‍💼 <b>الانسة ألاء</b>\n"
    "   📱 واتساب: <code>009631553048154</code>\n"
    "   ⏰ متاحة على مدار 24 ساعة\n\n"
    
    "📧 <u>قنوات اتصال إضافية:</u>\n"
    "• 📩 البريد الإلكتروني: MaenZahra@gmail.com\n"
    "• 📋 نموذج الاتصال: متاح على الموقع\n\n"
    
    "⚡ <u>لتحقيق أفضل تجربة دعم:</u>\n"
    "• 📝 حدد طبيعة استفسارك بوضوح\n"
    "• 🔢 أرفق رقم حسابك إن أمكن\n"
    "• 🖼️ أرفق لقطات شاشة للمشكلة\n"
    "• ⏳ كن صبوراً للحصول على أفضل حل\n\n"
    
    "⭐ <i>نحن هنا لضمان نجاحك في رحلة التداول</i>\n"
    "🤝 <i>فريق الدعم جاهز لمساعدتك في أي وقت</i>"
)

# ==============================
# دالة مساعدة للتعامل مع الرسائل المختلفة
# ==============================
async def safe_edit_message(callback_query: types.CallbackQuery, text: str, reply_markup=None):
    """دالة آمنة لتعديل الرسالة سواء كانت نصاً أو صورة"""
    try:
        await callback_query.message.edit_text(text, reply_markup=reply_markup, parse_mode="HTML")
    except Exception as e:
        try:
            await callback_query.message.delete()
            await callback_query.message.answer(text, reply_markup=reply_markup, parse_mode="HTML")
        except Exception as delete_error:
            await callback_query.message.answer(text, reply_markup=reply_markup, parse_mode="HTML")

# ==============================
# عرض قائمة الدعم من البداية (لزر العودة)
# ==============================
async def show_support_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(SUPPORT_TEXT, reply_markup=support_keyboard(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_support_module(dp):
    @dp.callback_query(lambda c: c.data == "support")
    async def show_support(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, SUPPORT_TEXT, support_keyboard())
        await callback_query.answer()