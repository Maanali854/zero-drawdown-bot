import logging
import asyncio
import os
import sys
from pathlib import Path
from aiogram import Bot, Dispatcher, types
from aiogram.types import BotCommand
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from dotenv import load_dotenv

# ==============================
# الإعدادات الأساسية للسيرفر
# ==============================
sys.path.append(str(Path(__file__).parent))
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

# ==============================
# إعداد السجل
# ==============================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_HOST = "https://your-domain.com"  # غير هذا لاسم نطاقك
WEBHOOK_PATH = f"/webhook/{BOT_TOKEN}"
WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"

# ==============================
# دوال العرض الرئيسية
# ==============================
async def show_main_menu(message: types.Message):
    """عرض القائمة الرئيسية"""
    try:
        from keyboards.keyboards import get_main_menu
        await message.answer(
            "مرحباً بك في بوت Zero Drawdown! 🌟\n"
            "اختر من القائمة أدناه:",
            reply_markup=get_main_menu()
        )
    except ImportError as e:
        logger.error(f"❌ خطأ في استيراد الكيبوردات: {e}")
        await message.answer("❌ حدث خطأ في تحميل القائمة، يرجى المحاولة لاحقاً")

# ==============================
# معالجة أوامر العودة
# ==============================
async def handle_back_commands(callback_query: types.CallbackQuery):
    """معالجة جميع أوامر العودة"""
    callback_data = callback_query.data
    
    try:
        if callback_data == "back_to_menu":
            await show_main_menu(callback_query.message)
            
        elif callback_data == "back_to_courses":
            try:
                from modules.courses_module import show_courses_menu
                await show_courses_menu(callback_query.message)
            except ImportError:
                await callback_query.message.answer("❌ وحدة الكورسات غير متاحة حالياً")
            
        elif callback_data == "back_to_faq":
            try:
                from modules.faq_module import show_faq_menu
                await show_faq_menu(callback_query.message)
            except ImportError:
                await callback_query.message.answer("❌ وحدة الأسئلة الشائعة غير متاحة حالياً")
        
        await callback_query.answer()
        
    except Exception as e:
        logger.error(f"❌ خطأ في معالجة العودة: {e}")
        await callback_query.answer("❌ حدث خطأ، يرجى المحاولة مرة أخرى", show_alert=True)

# ==============================
# إعداد Webhook
# ==============================
async def on_startup(bot: Bot):
    await bot.set_webhook(WEBHOOK_URL)
    logger.info(f"✅ Webhook configured: {WEBHOOK_URL}")

async def on_shutdown(bot: Bot):
    await bot.delete_webhook()
    logger.info("❌ Webhook deleted")

# ==============================
# الدالة الرئيسية مع Webhook
# ==============================
async def main_webhook():
    if not BOT_TOKEN:
        logger.error("❌ BOT_TOKEN غير موجود في ملف .env")
        return

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()

    # التسجيل الأساسي
    @dp.message(Command("start"))
    async def cmd_start(message: types.Message):
        await show_main_menu(message)

    @dp.message(Command("menu"))
    async def cmd_menu(message: types.Message):
        await show_main_menu(message)

    @dp.callback_query(lambda c: c.data.startswith('back_'))
    async def process_back_commands(callback_query: types.CallbackQuery):
        await handle_back_commands(callback_query)

    # تسجيل الوحدات
    def register_all_modules(dp):
        modules_registered = 0
        module_configs = [
            ("start_module", "register_start_module", "وحدة البداية"),
            ("academy_module", "register_academy_module", "وحدة الأكاديمية"),
            ("courses_module", "register_courses_module", "وحدة الكورسات"),
            ("faq_module", "register_faq_module", "وحدة الأسئلة الشائعة"),
            ("vip_module", "register_vip_module", "وحدة VIP"),
            ("payment_module", "register_payment_module", "وحدة الدفع"),
            ("stats_module", "register_stats_module", "وحدة الإحصائيات"),
            ("services_module", "register_services_module", "وحدة الخدمات"),
            ("support_module", "register_support_module", "وحدة الدعم"),
            ("verification_module", "register_verification_module", "وحدة التوثيق")
        ]
        
        for module_name, register_func, module_desc in module_configs:
            try:
                module = __import__(f"modules.{module_name}", fromlist=[register_func])
                getattr(module, register_func)(dp)
                modules_registered += 1
                logger.info(f"✅ تم تسجيل {module_desc}")
            except (ImportError, AttributeError) as e:
                logger.warning(f"⚠️ {module_desc} غير متاحة: {e}")
        
        logger.info(f"📊 تم تسجيل {modules_registered} وحدة بنجاح")
        return modules_registered

    register_all_modules(dp)

    # إعداد أوامر البوت
    await bot.set_my_commands([
        BotCommand(command="start", description="البدء مع Zero Drawdown Bot"),
        BotCommand(command="menu", description="عرض القائمة الرئيسية"),
    ])

    # إعداد Webhook
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    # إنشاء تطبيق aiohttp
    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
    )
    
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)
    
    return app

# ==============================
# التشغيل بـ Polling (إذا كان الاتصال متاحاً)
# ==============================
async def main_polling():
    try:
        if not BOT_TOKEN:
            logger.error("❌ BOT_TOKEN غير موجود في ملف .env")
            return

        bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
        dp = Dispatcher()

        # التسجيل الأساسي
        @dp.message(Command("start"))
        async def cmd_start(message: types.Message):
            await show_main_menu(message)

        @dp.message(Command("menu"))
        async def cmd_menu(message: types.Message):
            await show_main_menu(message)

        @dp.callback_query(lambda c: c.data.startswith('back_'))
        async def process_back_commands(callback_query: types.CallbackQuery):
            await handle_back_commands(callback_query)

        # تسجيل الوحدات
        def register_all_modules(dp):
            modules_registered = 0
            module_configs = [
                ("start_module", "register_start_module", "وحدة البداية"),
                ("academy_module", "register_academy_module", "وحدة الأكاديمية"),
                ("courses_module", "register_courses_module", "وحدة الكورسات"),
                ("faq_module", "register_faq_module", "وحدة الأسئلة الشائعة"),
                ("vip_module", "register_vip_module", "وحدة VIP"),
                ("payment_module", "register_payment_module", "وحدة الدفع"),
                ("stats_module", "register_stats_module", "وحدة الإحصائيات"),
                ("services_module", "register_services_module", "وحدة الخدمات"),
                ("support_module", "register_support_module", "وحدة الدعم"),
                ("verification_module", "register_verification_module", "وحدة التوثيق")
            ]
            
            for module_name, register_func, module_desc in module_configs:
                try:
                    module = __import__(f"modules.{module_name}", fromlist=[register_func])
                    getattr(module, register_func)(dp)
                    modules_registered += 1
                    logger.info(f"✅ تم تسجيل {module_desc}")
                except (ImportError, AttributeError) as e:
                    logger.warning(f"⚠️ {module_desc} غير متاحة: {e}")
            
            logger.info(f"📊 تم تسجيل {modules_registered} وحدة بنجاح")
            return modules_registered

        register_all_modules(dp)

        await bot.set_my_commands([
            BotCommand(command="start", description="البدء مع Zero Drawdown Bot"),
            BotCommand(command="menu", description="عرض القائمة الرئيسية"),
        ])

        logger.info("🚀 Bot is starting with Polling...")
        
        async with bot:
            await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
            
    except Exception as e:
        logger.error(f"❌ خطأ في تشغيل البوت: {e}")

# ==============================
# نقطة البداية
# ==============================
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 بدء تشغيل بوت Zero Drawdown")
    print("=" * 50)
    
    # اختيار طريقة التشغيل
    import socket
    try:
        # تحقق من الاتصال بالإنترنت
        socket.create_connection(("api.telegram.org", 443), timeout=5)
        print("✅ الاتصال بالإنترنت متاح - استخدام Polling")
        asyncio.run(main_polling())
    except OSError:
        print("❌ لا يوجد اتصال بالإنترنت - تحتاج Webhook")
        print("🔧 يرجى إعداد Webhook مع نطاق خاص بك")
        
    except KeyboardInterrupt:
        print("\n⏹️ تم إيقاف البوت بواسطة المستخدم")
    except Exception as e:
        print(f"❌ خطأ غير متوقع: {e}")