from aiogram import types
from keyboards.keyboards import get_main_menu, back_to_main_only

ACADEMY_TEXT = (
    "🏫 <b>أكاديمية Zero Drawdown</b> 🏫\n\n"
    
    "🎯 <u>ماهي الأكاديمية؟</u>\n"
    "مجموعة متكاملة من القنوات والغرف التعليمية تُعد مصدراً موثوقاً للمتداولين الباحثين عن توجيهات استثمارية مدروسة وتحليل محترف للأسواق المالية.\n\n"
    
    "📊 <u>ما نقدمه في الأكاديمية:</u>\n"
    "• 📈 توصيات اقتصادية متخصصة\n"
    "• 🔄 تحديثات فورية للأسواق\n"
    "• 📉 تحليل تقني متعمق\n"
    "• 🎓 دورات تعليمية شاملة\n"
    "• 👥 دعم جماعي وفردي\n\n"
    
    "🌐 <u>قنواتنا وغرف التدريب على التلغرام:</u>\n"
    "• 📚 <b>Beginners Customer Group</b>\n"
    "   ↳ مجموعة المبتدئين للتعلم الأساسي\n\n"
    "• 🔄 <b>Zero Drawdown | زيــرو انعـکاس</b>\n"
    "   ↳ القناة الرئيسية للتحليلات اليومية\n\n"
    "• ⭐ <b>Vip Signals Zero Drawdown</b>\n"
    "   ↳ قناة الإشارات المميزة VIP\n\n"
    "• 🎓 <b>غـرفة التـدريـب</b>\n"
    "   ↳ للتدريب العملي والمباشر\n\n"
    "• 📉 <b>غــرفة التحليل</b>\n"
    "   ↳ للتحليلات المتعمقة والمناقشات\n\n"
    
    "🛠️ <u>الأصول المالية المغطاة:</u>\n"
    "• 💰 العملات الرقمية (Crypto)\n"
    "• 📊 الأسهم العالمية (Stocks)\n"
    "• ⛽ السلع الأساسية (Commodities)\n"
    "• 💵 سوق الفوركس (Forex)\n"
    "• 📈 المؤشرات العالمية (Indices)\n\n"
    
    "👨‍🏫 <u>منهجية التعليم:</u>\n"
    "• 📖 تعليم نظري متدرج\n"
    "• 💻 تدريب عملي مباشر\n"
    "• 📝 اختبارات تقييمية\n"
    "• 🎯 متابعة شخصية\n"
    "• 🔄 تحديث مستمر للمحتوى\n\n"
    
    "🚀 <u>مميزات الانضمام للأكاديمية:</u>\n"
    "• ✅ محتوى تعليمي متكامل\n"
    "• ✅ فريق دعم متخصص\n"
    "• ✅ تحديثات مستمرة\n"
    "• ✅ مجتمع متداولين نشط\n"
    "• ✅ شهادات معتمدة\n\n"
    
    "📞 <u>للانضمام أو الاستفسار:</u>\n"
    "• ✈️ تليجرام: @MaenZahra\n"
    "• 📱 واتساب: +963958320036\n\n"
    
    "🎁 <i>جلسة تعريفية مجانية عند التسجيل!</i>"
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
# عرض قائمة الأكاديمية من البداية (لزر العودة)
# ==============================
async def show_academy_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(ACADEMY_TEXT, reply_markup=back_to_main_only(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_academy_module(dp):
    @dp.callback_query(lambda c: c.data == "academy")
    async def show_academy(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, ACADEMY_TEXT, back_to_main_only())
        await callback_query.answer()