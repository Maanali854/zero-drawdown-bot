from aiogram import types
from keyboards.keyboards import back_to_main_only

COMPLAINTS_TEXT = (
    "📝 <b>مركز الشكاوى والاقتراحات</b> 📝\n\n"
    
    "🎯 <u>مجالات الشكاوى والاستفسارات:</u>\n"
    "• 📊 شكاوى فنية وتداولية\n"
    "• 💳 مشاكل في المعاملات المالية\n"
    "• 👥 ملاحظات على خدمة العملاء\n"
    "• 💡 اقتراحات لتطوير الخدمات\n"
    "• ⚠️ بلاغات عن مشاكل تقنية\n\n"
    
    "👥 <u>قنوات التواصل المباشر:</u>\n"
    "• 🏆 <b>الإدارة العامة</b>\n"
    "   📱 واتساب: <code>00963958320036</code>\n"
    "   ✈️ تليجرام: @MaenZahra\n\n"
    "• 👩‍💼 <b>الانسة ألاء</b>\n"
    "   📱 واتساب: <code>009631553048154</code>\n"
    "   💼 متخصصة في متابعة الشكاوى\n\n"
    "• 📧 <b>البريد الإلكتروني الرسمي</b>\n"
    "   📩 aliharem86@gmail.com\n\n"
    
    "🕒 <u>أوقات متابعة الشكاوى:</u>\n"
    "• ⏰ متابعة على مدار 24 ساعة\n"
    "• 🚀 رد أولي خلال 30 دقيقة\n"
    "• 📅 حل المشكلة خلال 24-48 ساعة\n\n"
    
    "📋 <u>لضمان متابعة سريعة:</u>\n"
    "• 📝 اذكر طبيعة الشكوى بوضوح\n"
    "• 🔢 أرفق رقم حسابك إن أمكن\n"
    "• 🖼️ أرفق لقطات شاشة توضح المشكلة\n"
    "• ⏰ حدد وقت حدوث المشكلة\n"
    "• 💡 قدم اقتراحاتك للحل إن وجدت\n\n"
    
    "🔒 <u>ضمانات الخدمة:</u>\n"
    "• ✅ سرية تامة للبيانات\n"
    "• ✅ متابعة مستمرة للحالة\n"
    "• ✅ تحديث دوري بالمستجدات\n"
    "• ✅ حلول عملية وفعالة\n\n"
    
    "⭐ <i>نحن نعتذر عن أي إزعاج ونسعى لحل أي مشكلة تواجهك</i>\n"
    "🤝 <i>ملاحظاتك تساعدنا على التطوير المستمر</i>"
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
# عرض قائمة الشكاوى من البداية (لزر العودة)
# ==============================
async def show_complaints_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(COMPLAINTS_TEXT, reply_markup=back_to_main_only(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_complaints_module(dp):
    @dp.callback_query(lambda c: c.data == "complaints")
    async def show_complaints(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, COMPLAINTS_TEXT, back_to_main_only())
        await callback_query.answer()