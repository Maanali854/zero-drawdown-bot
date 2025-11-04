from aiogram import types
from aiogram.filters import Command
import os
import aiofiles
from keyboards.keyboards import get_main_menu, courses_submenu, back_to_main_only

WELCOME_TEXT = (
    "مرحبًا بك في <b>Zero Drawdown Bot</b>\n\n"
    "🤖 الذكاء التحليلي في خدمة تداولك حيث تتحول البيانات إلى قرارات ناجحة.\n\n"
    "استخدم الأزرار أدناه للتنقل بين أقسام البوت."
)

# ==============================
# نصوص الكورسات الفرعية
# ==============================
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
# دالة إرسال الصورة الترحيبية
# ==============================
async def send_welcome_with_photo(message: types.Message):
    """إرسال الرسالة الترحيبية مع الصورة"""
    try:
        # المسار الصحيح للصورة - ابحث في المجلد الرئيسي للمشروع
        project_root = os.path.dirname(os.path.dirname(__file__))
        image_path = os.path.join(project_root, '122.jpg')
        
        print(f"🔍 البحث عن الصورة في: {image_path}")
        
        if os.path.exists(image_path):
            print("✅ الصورة موجودة، جاري الإرسال...")
            # الطريقة المباشرة مع معالجة الأخطاء
            async with aiofiles.open(image_path, 'rb') as photo_file:
                photo_bytes = await photo_file.read()
                
            await message.answer_photo(
                types.BufferedInputFile(photo_bytes, filename='welcome.jpg'),
                caption=WELCOME_TEXT,
                reply_markup=get_main_menu(),
                parse_mode="HTML"
            )
            print("✅ تم إرسال الصورة بنجاح!")
        else:
            # حاول البحث في المجلد الحالي أيضاً
            current_dir_image = os.path.join(os.path.dirname(__file__), '122.jpg')
            if os.path.exists(current_dir_image):
                print("✅ وجدت الصورة في المجلد الحالي، جاري الإرسال...")
                async with aiofiles.open(current_dir_image, 'rb') as photo_file:
                    photo_bytes = await photo_file.read()
                    
                await message.answer_photo(
                    types.BufferedInputFile(photo_bytes, filename='welcome.jpg'),
                    caption=WELCOME_TEXT,
                    reply_markup=get_main_menu(),
                    parse_mode="HTML"
                )
            else:
                await message.answer(WELCOME_TEXT, reply_markup=get_main_menu(), parse_mode="HTML")
                print(f"⚠️ الصورة غير موجودة في أي من المسارات التالية:")
                print(f"1. {image_path}")
                print(f"2. {current_dir_image}")
                
    except Exception as e:
        print(f"❌ خطأ في إرسال الصورة: {e}")
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu(), parse_mode="HTML")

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
# معالج زر الرجوع إلى القائمة الرئيسية
# ==============================
async def handle_back_to_menu(callback_query: types.CallbackQuery):
    await safe_edit_message(
        callback_query,
        "مرحبًا بك مجددًا في <b>Zero Drawdown Bot</b>\n\n"
        "🤖 الذكاء التحليلي في خدمة تداولك حيث تتحول البيانات إلى قرارات ناجحة.\n\n"
        "استخدم الأزرار أدناه للتنقل بين أقسام البوت.",
        get_main_menu()
    )
    await callback_query.answer()

# ==============================
# تسجيل المعالجات
# ==============================
def register_start_module(dp):
    # ✅ أمر /start أو الكلمات المشابهة - مع الصورة الترحيبية
    @dp.message(Command("start", "menu"))
    async def cmd_start(message: types.Message):
        await send_welcome_with_photo(message)

    # ✅ معالج النص "القائمة"
    @dp.message(lambda message: message.text and message.text.strip().lower() in ["القائمة", "menu", "الرئيسية"])
    async def handle_menu_text(message: types.Message):
        await send_welcome_with_photo(message)

    # 📚 عرض القائمة الفرعية للكورسات
    @dp.callback_query(lambda c: c.data == "courses")
    async def show_courses(callback_query: types.CallbackQuery):
        await safe_edit_message(
            callback_query,
            "📚 <b>قسم الكورسات التعليمية</b>\n\n"
            "اختر ما ترغب بمعرفته عن الكورسات والبرامج التدريبية:",
            courses_submenu()
        )
        await callback_query.answer()

    # 📖 نبذة عن الكوتش معن
    @dp.callback_query(lambda c: c.data == "course_intro")
    async def course_intro(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, COURSE_INTRO, back_to_main_only())
        await callback_query.answer()

    # 🎓 حول الكورسات
    @dp.callback_query(lambda c: c.data == "course_details")
    async def course_details(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, COURSE_DETAILS, back_to_main_only())
        await callback_query.answer()

    # 📌 شروط الانضمام للكورسات وغرف التدريب
    @dp.callback_query(lambda c: c.data == "course_conditions")
    async def course_conditions(callback_query: types.CallbackQuery):
        await safe_edit_message(callback_query, COURSE_CONDITIONS, back_to_main_only())
        await callback_query.answer()