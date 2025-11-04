from aiogram import types
from keyboards.keyboards import payment_keyboard, back_to_main_only

PAYMENT_TEXT = (
    "💳 <b>طرق الدفع والاشتراك</b> 💳\n\n"
    
    "🔄 <u>الخيارات المتوفرة:</u>\n"
    "• 🏦 تحويل بنكي عالمي\n"
    "• ₿ عملات رقمية (USDT / BTC)\n"
    "• 🇸🇾 تحويل محلي داخل سوريا\n\n"
    
    "📋 <u>خطوات الإشتراك:</u>\n"
    "1. اختر طريقة الدفع المناسبة\n"
    "2. تواصل مع فريق المبيعات\n"
    "3. تأكد من تفاصيل التحويل\n"
    "4. أرسل إثبات الدفع\n"
    "5. احصل على تفعيل فوري\n\n"
    
    "👥 <u>فريق المبيعات والدعم:</u>\n"
    "• 🏆 <b>الكوتش معن زهرة</b>\n"
    "   📱 واتساب: <code>00963958320036</code>\n"
    "   ✈️ تليجرام: @MaenZahra\n\n"
    "• 👩‍💼 <b>الانسة ألاء</b>\n"
    "   📱 واتساب: <code>009631553048154</code>\n"
    "   💼 متخصصة في استقبال المدفوعات\n\n"
    "• 💼 <b>فريق الدعم المالي</b>\n"
    "   📱 واتساب: <code>00963983336075</code>\n\n"
    
    "🕒 <u>أوقات الاستقبال:</u>\n"
    "• ⏰ خدمة على مدار 24 ساعة\n"
    "• 🚀 تفعيل فوري بعد التأكد\n"
    "• 📞 متابعة مستمرة\n\n"
    
    "🔒 <u>ضمانات الأمان:</u>\n"
    "• ✅ معاملات آمنة ومشفرة\n"
    "• ✅ إيصالات رسمية\n"
    "• ✅ متابعة حتى التأكيد\n"
    "• ✅ سرية تامة للبيانات\n\n"
    
    "💡 <u>نصائح مهمة:</u>\n"
    "• تأكد من صحة بيانات التحويل\n"
    "• احتفظ بصورة من إثبات الدفع\n"
    "• راجع تفاصيل الباقة المطلوبة\n"
    "• اسأل عن العروض المتاحة\n\n"
    
    "⭐ <i>نضمن لك تجربة دفع آمنة وسهلة</i>\n"
    "💰 <i>استثمار ناجح يبدأ بخطوة آمنة</i>"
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
# عرض قائمة الدفع من البداية (لزر العودة)
# ==============================
async def show_payment_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(PAYMENT_TEXT, reply_markup=payment_keyboard(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_payment_module(dp):
    @dp.callback_query(lambda c: c.data == "payment")
    async def show_payment(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, PAYMENT_TEXT, payment_keyboard())
        await callback_query.answer()