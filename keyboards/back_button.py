from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

class BackButton:
    """نظام متكامل لإدارة أزرار العودة بمستويات متعددة"""
    
    @staticmethod
    def to_main_menu():
        """العودة للقائمة الرئيسية فقط"""
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ])
    
    @staticmethod
    def to_courses_with_main():
        """العودة للكورسات + الرئيسية (للقوائم الفرعية في الكورسات)"""
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى قائمة الكورسات", callback_data="back_to_courses")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ])
    
    @staticmethod
    def to_faq_with_main():
        """العودة للأسئلة + الرئيسية (للقوائم الفرعية في الأسئلة)"""
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔙 العودة إلى الأسئلة الشائعة", callback_data="back_to_faq")],
            [InlineKeyboardButton(text="🔙 العودة إلى القائمة الرئيسية", callback_data="back_to_menu")]
        ])
    
    @staticmethod
    def to_section_only(section_name, section_data):
        """العودة للقسم الفرعي فقط (بدون الرئيسية)"""
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=f"🔙 العودة إلى {section_name}", callback_data=section_data)]
        ])

# إصدارات مختصرة للاستخدام السريع
MAIN_BACK = BackButton.to_main_menu()
COURSES_BACK = BackButton.to_courses_with_main()
FAQ_BACK = BackButton.to_faq_with_main()
BACK_TO_COURSES_ONLY = BackButton.to_section_only("الكورسات", "courses")
BACK_TO_FAQ_ONLY = BackButton.to_section_only("الأسئلة الشائعة", "faqs")