from aiogram import types
from keyboards.keyboards import back_to_main_only

VIP_TEXT = (
    "⭐ <b>قناة VIP SIGNAL ZERO DRAWDOWN</b> ⭐\n\n"
    "🚀 <u>لماذا نتميز؟</u>\n"
    "قناة متخصصة في تقديم توصيات تداول احترافية مبنية على تحليل دقيق يجمع بين الخبرة الفنية والقراءة الذكية لحركة السوق.\n\n"
    
    "👨‍💻 <u>فريقنا:</u>\n"
    "محللون ذوو خبرة طويلة في الأسواق المالية، قادرون على تحديد فرص دخول قوية بأقل مخاطرة ممكنة.\n\n"
    
    "🎯 <u>أسلوبنا:</u>\n"
    "• 📈 منهجي يهدف لتحقيق نمو ثابت\n"
    "• 💼 التزام صارم بإدارة رأس المال\n"
    "• 💰 تحقيق أرباح مستمرة\n"
    "• 🛡️ تجنب السحب (Zero Drawdown)\n\n"
    
    "✨ <u>مميزات الاشتراك:</u>\n"
    "• 🔔 إشعارات فورية بالتوصيات\n"
    "• 📊 تحليلات متعمقة يومية\n"
    "• 🎓 دعم فني مباشر\n"
    "• 📚 مواد تعليمية حصرية\n"
    "• ⏰ متابعة 24/5\n\n"
    
    "💎 <u>باقة الاشتراك:</u>\n"
    "• 💵 <b>القيمة الشهرية:</b> 50 دولار\n"
    "• 💳 <b>طرق الدفع:</b> متعددة وميسرة\n"
    "• 📩 <b>للتواصل والاشتراك:</b> @MaenZahra\n\n"
    
    "📞 <u>للاستفسار والاشتراك:</u>\n"
    "• 📱 واتساب: <code>00963958320036</code>\n"
    "• ✈️ تليجرام: @MaenZahra\n\n"
    
    "⚡ <i>انضم الآن وابدأ رحلتك نحو تداول احترافي</i>\n"
    "🎯 <i>نتائج ملموسة وخدمة مميزة تنتظرك</i>"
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
# عرض قائمة VIP من البداية (لزر العودة)
# ==============================
async def show_vip_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(VIP_TEXT, reply_markup=back_to_main_only(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_vip_module(dp):
    @dp.callback_query(lambda c: c.data == "vip")
    async def show_vip(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, VIP_TEXT, back_to_main_only())
        await callback_query.answer()