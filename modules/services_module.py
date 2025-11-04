from aiogram import types
from keyboards.keyboards import back_to_main_only

SERVICES_TEXT = (
    "🛠️ <b>خدمات الأكاديمية الشاملة</b> 🛠️\n\n"
    
    "🎯 <u>باقة الخدمات الأساسية:</u>\n"
    "• 📊 <b>توصيات يومية دقيقة</b>\n"
    "   ↳ تحليلات واقعية وإشارات تداول مدروسة\n\n"
    "• 🛡️ <b>إدارة صارمة للمخاطر</b>\n"
    "   ↳ وقف خسارة وجني أرباح محكم\n\n"
    "• 🕒 <b>دعم فني 24/7</b>\n"
    "   ↳ فريق دعم متاح على مدار الساعة\n\n"
    "• 🎓 <b>تعليم مجاني وتدريب مباشر</b>\n"
    "   ↳ دورات تعليمية وجلسات تدريبية حية\n\n"
    
    "✨ <u>خدمات إضافية مميزة:</u>\n"
    "• 📈 <b>تحليل فني متقدم</b>\n"
    "   ↳ استخدام أحدث أدوات التحليل التقني\n\n"
    "• 💼 <b>إدارة المحافظ الاستثمارية</b>\n"
    "   ↳ استشارات متخصصة لإدارة رأس المال\n\n"
    "• 🔄 <b>متابعة السوق لحظة بلحظة</b>\n"
    "   ↳ تحديثات فورية لتحركات الأسواق\n\n"
    "• 📚 <b>مواد تعليمية حصرية</b>\n"
    "   ↳ كتب، فيديوهات، ونماذج عملية\n\n"
    
    "🎁 <b><u>عروض وبونصات متاحة:</u></b>\n"
    "• 🎊 <b>عروض ترحيبية:</b> قد تشمل هدايا نقدية\n"
    "• 📦 <b>بونصات إيداع:</b> تصل إلى 100% في عروض محددة\n"
    "• 👥 <b>برنامج إحالة:</b> عمولة على إحالة الأصدقاء\n"
    "• 🏆 <b>مكافآت تميز:</b> لمتداولينا المتميزين\n"
    "• 📚 <b>عروض تعليمية:</b> دورات مجانية في مناسبات خاصة\n"
    "• 💝 <b>عروض موسمية:</b> خصومات في الأعياد والمناسبات\n\n"
    
    "💰 <u>إمكانية الحصول على:</u>\n"
    "• ✅ هدايا نقدية عند تحقيق شروط محددة\n"
    "• ✅ بونصات إضافية على الإيداعات\n"
    "• ✅ مشاركة في برامج المكافآت\n"
    "• ✅ فرص للفوز بدورات مجانية\n"
    "• ✅ خصومات حصرية للأعضاء النشطين\n\n"
    
    "🏆 <u>مميزات حصرية لأعضاء الأكاديمية:</u>\n"
    "• ✅ تحليلات مسبقة قبل تحرك السوق\n"
    "• ✅ تقارير أداء أسبوعية وشهرية\n"
    "• ✅ جلسات أسئلة مباشرة مع الخبراء\n"
    "• ✅ أولوية في العروض والتخفيضات\n"
    "• ✅ شهادات مشاركة معتمدة\n\n"
    
    "📞 <u>للاستفسار عن العروض الحالية:</u>\n"
    "• 📱 واتساب: <code>00971553048145</code>\n"
    "• ✈️ تليجرام: @MaenZahra\n"
    "• 📧 إيميل: info@zerodrawdown.com\n\n"
    
    "💡 <i>اتصل بنا لمعرفة العروض والبونصات المتاحة حالياً</i>\n"
    "🎯 <i>احصل على استشارة مجانية وخطة تداول شخصية</i>\n"
    "⚡ <i>العروض محدودة وتخضع لشروط وأحكام</i>"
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
# عرض قائمة الخدمات من البداية (لزر العودة)
# ==============================
async def show_services_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(SERVICES_TEXT, reply_markup=back_to_main_only(), parse_mode="HTML")

# ==============================
# تسجيل المعالجات
# ==============================
def register_services_module(dp):
    @dp.callback_query(lambda c: c.data == "services")
    async def show_services(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, SERVICES_TEXT, back_to_main_only())
        await callback_query.answer()