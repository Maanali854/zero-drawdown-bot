from aiogram import types
from keyboards.keyboards import back_to_main_only

# ملاحظة: هذه بيانات تجريبية — يمكنك ربطها بقاعدة بيانات لاحقًا
STATS_TEXT = (
    "📊 <b>إحصائيات الأداء الشاملة</b> 📊\n\n"
    
    "🎯 <u>الأداء العام الشامل:</u>\n"
    "• 📈 إجمالي التوصيات: <b>120</b>\n"
    "• ✅ التوصيات الناجحة: <b>88</b>\n"
    "• ❌ التوصيات غير الناجحة: <b>32</b>\n"
    "• 📊 نسبة النجاح الإجمالية: <b>73%</b> 🎉\n\n"
    
    "💰 <u>الأداء المالي:</u>\n"
    "• 🏆 إجمالي الأرباح: <b>+1,250</b> نقطة\n"
    "• 📉 أقصى سحب: <b>3%</b> ⚠️\n"
    "• 📈 متوسط الربح: <b>+14.2</b> نقطة\n"
    "• 📉 متوسط الخسارة: <b>-8.5</b> نقطة\n\n"
    
    "📅 <u>أداء الأسبوع الحالي (نقاط):</u>\n"
    "• الاثنين: <code>+12 نقطة</code> 📈\n"
    "• الثلاثاء: <code>+5 نقاط</code> 📈\n"
    "• الأربعاء: <code>-3 نقاط</code> 📉\n"
    "• الخميس: <code>+8 نقاط</code> 📈\n"
    "• الجمعة: <code>+10 نقاط</code> 📈\n"
    "• 🏅 إجمالي الأسبوع: <b>+32 نقطة</b> 🎯\n\n"
    
    "⏰ <u>أفضل أوقات التداول:</u>\n"
    "• 🌅 جلسة لندن: <b>68% نجاح</b>\n"
    "• 🌆 جلسة نيويورك: <b>72% نجاح</b>\n"
    "• 🌃 جلسة آسيا: <b>61% نجاح</b>\n\n"
    
    "💹 <u>أفضل أزواج العملات:</u>\n"
    "• EUR/USD: <b>78% نجاح</b> 🥇\n"
    "• GBP/USD: <b>71% نجاح</b> 🥈\n"
    "• XAU/USD: <b>69% نجاح</b> 🥉\n\n"
    
    "📈 <i>الإحصائيات تُحدث آلياً كل 4 ساعات</i>\n"
    "🔄 <i>آخر تحديث: قبل 2 ساعة</i>"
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
# عرض قائمة الإحصائيات من البداية (لزر العودة)
# ==============================
async def show_stats_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(STATS_TEXT, reply_markup=back_to_main_only(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_stats_module(dp):
    @dp.callback_query(lambda c: c.data == "stats")
    async def show_stats(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, STATS_TEXT, back_to_main_only())
        await callback_query.answer()