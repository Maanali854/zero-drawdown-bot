from aiogram import types
from keyboards.keyboards import courses_submenu, back_to_courses_keyboard, back_to_main_only

# ===============================
# نصوص الكورسات
# ===============================
COURSE_INTRO = (
    "👨‍🏫 <b>نبذة عن الكوتش معن زهرة</b>\n\n"
    
    "🌟 <u>رحلة الكوتش معن:</u>\n"
    "متداول متمرس يكرّس عمله لمساعدة الآخرين على رؤية السوق بعيون أوضح. "
    "بدأ رحلته في التداول مثل كثير من المتداولين، بخسائر وضياع وتعلّق بالمؤشرات والاستراتيجيات المتنوعة.\n\n"
    
    "💡 <u>التحول النوعي:</u>\n"
    "اكتشف مع الوقت أن سر النجاح يكمن في التركيز والعِلم الصحيح. "
    "اليوم يقدّم خبرته بأسلوب بسيط وواقعي، بعيدًا عن التلميع والوعود الكاذبة.\n\n"
    
    "🎯 <u>المنهجية التعليمية:</u>\n"
    "• 📚 محتوى تعليمي عملي قائم على مدرسة ICT و SMC\n"
    "• 🎓 مناسب للمبتدئين وأصحاب الخبرة\n"
    "• 💼 تركيز على التداول الواقعي والعملي\n"
    "• 🛡️ تقليل الخسائر وزيادة الأرباح\n\n"
    
    "🏆 <u>الأهداف:</u>\n"
    "• ✅ إيصال مفهوم التداول الواقعي\n"
    "• ✅ بناء عقلية تداول احترافية\n"
    "• ✅ مشاركة نصائح وأدوات مجانية\n"
    "• ✅ دعم المتداولين في رحلتهم\n\n"
    
    "🔗 <u>للاطلاع على النتائج:</u>\n"
    "📸 إنستجرام: https://www.instagram.com/maen.zahraa/\n\n"
    
    "⭐ <i>خبرة عملية تتحول إلى تعليم متميز</i>"
)

COURSE_DETAILS = (
    "🎓 <b>الكورسات التعليمية في أكاديمية ZERO DRAWDOWN</b> 🎓\n\n"
    
    "🏗️ <u>أهمية الكورسات:</u>\n"
    "تمثل الكورسات حجر الأساس لأي متداول يرغب في بناء مسيرة احترافية في الأسواق المالية.\n\n"
    
    "📚 <u>المحاور التعليمية الأساسية:</u>\n"
    "• 📊 <b>التحليل الفني الكلاسيكي</b>\n"
    "   ↳ قراءة حركة السعر بدقة\n"
    "   ↳ فهم الدعوم والمقاومات والترندات\n"
    "   ↳ استخدام الشموع اليابانية بشكل احترافي\n\n"
    
    "• 💰 <b>منهجية SMC (Smart Money Concepts)</b>\n"
    "   ↳ فهم حركة المال الذكي في السوق\n"
    "   ↳ تحديد مناطق السيولة الحقيقية\n"
    "   ↳ تحليل العرض والطلب بشكل عملي\n\n"
    
    "• 🏦 <b>استراتيجية ICT (Inner Circle Trader)</b>\n"
    "   ↳ فهم سلوك المؤسسات الكبرى\n"
    "   ↳ تحليل دخول وخروج المؤسسات\n"
    "   ↳ تحديد نقاط دخول قوية بأقل مخاطرة\n\n"
    
    "🎯 <u>النتائج المتوقعة:</u>\n"
    "• ✅ فهم عميق لحركة السوق\n"
    "• ✅ اتخاذ قرارات تداول مدروسة\n"
    "• ✅ تنفيذ صفقات ناجحة بثقة\n"
    "• ✅ إدارة صارمة لرأس المال\n"
    "• ✅ تقليل المخاطر وزيادة الأرباح\n\n"
    
    "🚀 <i>منهجية متكاملة تخلق متداولاً محترفاً</i>"
)

COURSE_CONDITIONS = (
    "📋 <b>شروط الانضمام للكورسات وغرف التدريب</b> 📋\n\n"
    
    "🎯 <u>متطلبات القبول:</u>\n"
    "للانضمام إلى الكورسات الاحترافية في التحليل الفني ومدارس ICT و SMC\n\n"
    
    "📝 <u>خطوات التسجيل:</u>\n"
    "1️⃣ <b>فتح حساب حقيقي</b>\n"
    "   • في شركة ONEROYAL عبر الرابط الرسمي\n"
    "   • 🔗 الرابط: https://vc.cabinet.oneroyal.com/ar/links/go/11726\n\n"
    
    "2️⃣ <b>إجراء الإيداع الأولي</b>\n"
    "   • مبلغ لا يقل عن 30$\n"
    "   • في الحساب المفتوح عبر الرابط أعلاه\n\n"
    
    "3️⃣ <b>تأكيد التسجيل</b>\n"
    "   • التواصل مع الكوتش معن زهرة\n"
    "   • تقديم إثبات فتح الحساب والإيداع\n\n"
    
    "👨‍💼 <u>للتواصل والتسجيل:</u>\n"
    "• 📱 واتساب: <code>+963958320036</code>\n"
    "• ✈️ تليجرام: @MaenZahra\n\n"
    
    "🏆 <u>مميزات الانضمام:</u>\n"
    "• ✅ دخول غرف التدريب الحية\n"
    "• ✅ مواد تعليمية شاملة\n"
    "• ✅ متابعة مباشرة من الكوتش\n"
    "• ✅ شهادة إتمام معتمدة\n"
    "• ✅ دعم فني مستمر\n\n"
    
    "⏰ <i>الأماكن محدودة في كل دفعة تدريبية</i>\n"
    "🚀 <i>احجز مكانك اليوم وابدأ رحلتك في التداول المحترف</i>"
)

# ==============================
# دالة مساعدة للتعامل مع الرسائل المختلفة
# ==============================
async def safe_edit_message(callback_query: types.CallbackQuery, text: str, reply_markup=None):
    """دالة آمنة لتعديل الرسالة سواء كانت نصاً أو صورة"""
    try:
        await callback_query.message.edit_text(text, reply_markup=reply_markup, parse_mode="HTML")
    except Exception:
        try:
            await callback_query.message.delete()
            await callback_query.message.answer(text, reply_markup=reply_markup, parse_mode="HTML")
        except Exception:
            await callback_query.message.answer(text, reply_markup=reply_markup, parse_mode="HTML")

# ===============================
# عرض قائمة الكورسات من البداية (لزر العودة)
# ===============================
async def show_courses_menu(message: types.Message):
    """للاستخدام من معالجات العودة"""
    await message.answer(
        "📚 <b>قسم الكورسات التعليمية</b>\n\n"
        "اختر ما ترغب بمعرفته عن الكورسات والبرامج التدريبية:",
        reply_markup=courses_submenu(),
        parse_mode="HTML"
    )

# ===============================
# تسجيل المعالجات
# ===============================
def register_courses_module(dp):
    # عند الضغط على زر الكورسات الرئيسي
    @dp.callback_query(lambda c: c.data == "courses")
    async def show_courses(cb: types.CallbackQuery):
        await safe_edit_message(
            cb,
            "📚 <b>قسم الكورسات التعليمية</b>\n\n"
            "اختر ما ترغب بمعرفته عن الكورسات والبرامج التدريبية:",
            courses_submenu()
        )
        await cb.answer()

    # معالج زر العودة إلى قائمة الكورسات
    @dp.callback_query(lambda c: c.data == "back_to_courses")
    async def back_to_courses_handler(cb: types.CallbackQuery):
        await show_courses_menu(cb.message)
        await cb.answer()

    # عند الضغط على كل زر فرعي
    @dp.callback_query(lambda c: c.data == "course_intro")
    async def show_course_intro(cb: types.CallbackQuery):
        await safe_edit_message(cb, COURSE_INTRO, back_to_courses_keyboard())
        await cb.answer()

    @dp.callback_query(lambda c: c.data == "course_details")
    async def show_course_details(cb: types.CallbackQuery):
        await safe_edit_message(cb, COURSE_DETAILS, back_to_courses_keyboard())
        await cb.answer()

    @dp.callback_query(lambda c: c.data == "course_conditions")
    async def show_course_conditions(cb: types.CallbackQuery):
        await safe_edit_message(cb, COURSE_CONDITIONS, back_to_courses_keyboard())
        await cb.answer()