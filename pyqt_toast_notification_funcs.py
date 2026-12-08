"""مولّد تلقائياً — مكتبة pyqt_toast_notification لـ APL.

مكتبة pyqttoast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyqttoast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYQT_TOAST_NOTIFICATION_FUNCS = {
    "بيقتوست_أسقط_شادو_أسقط_شادو": "pyqttoast.drop_shadow.DropShadow",
    "بيقتوست_أسقط_شادو_أسقط_شادو_ريسيز": "pyqttoast.drop_shadow.DropShadow.resize",
    "بيقتوست_توست_توست": "pyqttoast.toast.Toast",
    "بيقتوست_توست_توست_ابلي_بريسيت": "pyqttoast.toast.Toast.applyPreset",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_اليجنمينت": "pyqttoast.toast.Toast.getCloseButtonAlignment",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_حجم": "pyqttoast.toast.Toast.getCloseButtonSize",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_مارجين_بوتوم": "pyqttoast.toast.Toast.getCloseButtonMarginBottom",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_مارجين_توب": "pyqttoast.toast.Toast.getCloseButtonMarginTop",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_مارجين_يسار": "pyqttoast.toast.Toast.getCloseButtonMarginLeft",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_مارجين_يمين": "pyqttoast.toast.Toast.getCloseButtonMarginRight",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_مارجينس": "pyqttoast.toast.Toast.getCloseButtonMargins",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_هيغت": "pyqttoast.toast.Toast.getCloseButtonHeight",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_ويدث": "pyqttoast.toast.Toast.getCloseButtonWidth",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_يكون": "pyqttoast.toast.Toast.getCloseButtonIcon",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_يكون_حجم": "pyqttoast.toast.Toast.getCloseButtonIconSize",
    "بيقتوست_توست_توست_جلب_أغلق_بوتون_يكون_كولور": "pyqttoast.toast.Toast.getCloseButtonIconColor",
    "بيقتوست_توست_توست_جلب_باكجراوند_كولور": "pyqttoast.toast.Toast.getBackgroundColor",
    "بيقتوست_توست_توست_جلب_بوردير_راديوس": "pyqttoast.toast.Toast.getBorderRadius",
    "بيقتوست_توست_توست_جلب_بوسيتيون": "pyqttoast.toast.Toast.getPosition",
    "بيقتوست_توست_توست_جلب_بوسيتيون_ريلاتيف_إلى_ويدجيت": "pyqttoast.toast.Toast.getPositionRelativeToWidget",
    "بيقتوست_توست_توست_جلب_تيتل": "pyqttoast.toast.Toast.getTitle",
    "بيقتوست_توست_توست_جلب_تيتل_فونت": "pyqttoast.toast.Toast.getTitleFont",
    "بيقتوست_توست_توست_جلب_تيتل_كولور": "pyqttoast.toast.Toast.getTitleColor",
    "بيقتوست_توست_توست_جلب_ثابت_سكرين": "pyqttoast.toast.Toast.getFixedScreen",
    "بيقتوست_توست_توست_جلب_دوراتيون": "pyqttoast.toast.Toast.getDuration",
    "بيقتوست_توست_توست_جلب_دوراتيون_بار_كولور": "pyqttoast.toast.Toast.getDurationBarColor",
    "بيقتوست_توست_توست_جلب_سباسينج": "pyqttoast.toast.Toast.getSpacing",
    "بيقتوست_توست_توست_جلب_عدد": "pyqttoast.toast.Toast.getCount",
    "بيقتوست_توست_توست_جلب_فاد_اوت_دوراتيون": "pyqttoast.toast.Toast.getFadeOutDuration",
    "بيقتوست_توست_توست_جلب_فاد_ين_دوراتيون": "pyqttoast.toast.Toast.getFadeInDuration",
    "بيقتوست_توست_توست_جلب_فيسيبل_عدد": "pyqttoast.toast.Toast.getVisibleCount",
    "بيقتوست_توست_توست_جلب_كويويد_عدد": "pyqttoast.toast.Toast.getQueuedCount",
    "بيقتوست_توست_توست_جلب_مارجين_بوتوم": "pyqttoast.toast.Toast.getMarginBottom",
    "بيقتوست_توست_توست_جلب_مارجين_توب": "pyqttoast.toast.Toast.getMarginTop",
    "بيقتوست_توست_توست_جلب_مارجين_يسار": "pyqttoast.toast.Toast.getMarginLeft",
    "بيقتوست_توست_توست_جلب_مارجين_يمين": "pyqttoast.toast.Toast.getMarginRight",
    "بيقتوست_توست_توست_جلب_مارجينس": "pyqttoast.toast.Toast.getMargins",
    "بيقتوست_توست_توست_جلب_ماكسيموم_عند_سكرين": "pyqttoast.toast.Toast.getMaximumOnScreen",
    "بيقتوست_توست_توست_جلب_نص": "pyqttoast.toast.Toast.getText",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_سباسينج": "pyqttoast.toast.Toast.getTextSectionSpacing",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_مارجين_بوتوم": "pyqttoast.toast.Toast.getTextSectionMarginBottom",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_مارجين_توب": "pyqttoast.toast.Toast.getTextSectionMarginTop",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_مارجين_يسار": "pyqttoast.toast.Toast.getTextSectionMarginLeft",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_مارجين_يمين": "pyqttoast.toast.Toast.getTextSectionMarginRight",
    "بيقتوست_توست_توست_جلب_نص_سيكتيون_مارجينس": "pyqttoast.toast.Toast.getTextSectionMargins",
    "بيقتوست_توست_توست_جلب_نص_فونت": "pyqttoast.toast.Toast.getTextFont",
    "بيقتوست_توست_توست_جلب_نص_كولور": "pyqttoast.toast.Toast.getTextColor",
    "بيقتوست_توست_توست_جلب_وفسيت": "pyqttoast.toast.Toast.getOffset",
    "بيقتوست_توست_توست_جلب_وفسيت_X": "pyqttoast.toast.Toast.getOffsetX",
    "بيقتوست_توست_توست_جلب_وفسيت_Y": "pyqttoast.toast.Toast.getOffsetY",
    "بيقتوست_توست_توست_جلب_يكون": "pyqttoast.toast.Toast.getIcon",
    "بيقتوست_توست_توست_جلب_يكون_حجم": "pyqttoast.toast.Toast.getIconSize",
    "بيقتوست_توست_توست_جلب_يكون_سيباراتور_كولور": "pyqttoast.toast.Toast.getIconSeparatorColor",
    "بيقتوست_توست_توست_جلب_يكون_سيباراتور_ويدث": "pyqttoast.toast.Toast.getIconSeparatorWidth",
    "بيقتوست_توست_توست_جلب_يكون_سيكتيون_مارجين_بوتوم": "pyqttoast.toast.Toast.getIconSectionMarginBottom",
    "بيقتوست_توست_توست_جلب_يكون_سيكتيون_مارجين_توب": "pyqttoast.toast.Toast.getIconSectionMarginTop",
    "بيقتوست_توست_توست_جلب_يكون_سيكتيون_مارجين_يسار": "pyqttoast.toast.Toast.getIconSectionMarginLeft",
    "بيقتوست_توست_توست_جلب_يكون_سيكتيون_مارجين_يمين": "pyqttoast.toast.Toast.getIconSectionMarginRight",
    "بيقتوست_توست_توست_جلب_يكون_سيكتيون_مارجينس": "pyqttoast.toast.Toast.getIconSectionMargins",
    "بيقتوست_توست_توست_جلب_يكون_كولور": "pyqttoast.toast.Toast.getIconColor",
    "بيقتوست_توست_توست_جلب_يكون_مارجين_بوتوم": "pyqttoast.toast.Toast.getIconMarginBottom",
    "بيقتوست_توست_توست_جلب_يكون_مارجين_توب": "pyqttoast.toast.Toast.getIconMarginTop",
    "بيقتوست_توست_توست_جلب_يكون_مارجين_يسار": "pyqttoast.toast.Toast.getIconMarginLeft",
    "بيقتوست_توست_توست_جلب_يكون_مارجين_يمين": "pyqttoast.toast.Toast.getIconMarginRight",
    "بيقتوست_توست_توست_جلب_يكون_مارجينس": "pyqttoast.toast.Toast.getIconMargins",
    "بيقتوست_توست_توست_ريسيت": "pyqttoast.toast.Toast.reset",
    "بيقتوست_توست_توست_شو": "pyqttoast.toast.Toast.show",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_اليجنمينت": "pyqttoast.toast.Toast.setCloseButtonAlignment",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_حجم": "pyqttoast.toast.Toast.setCloseButtonSize",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_مارجين_بوتوم": "pyqttoast.toast.Toast.setCloseButtonMarginBottom",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_مارجين_توب": "pyqttoast.toast.Toast.setCloseButtonMarginTop",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_مارجين_يسار": "pyqttoast.toast.Toast.setCloseButtonMarginLeft",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_مارجين_يمين": "pyqttoast.toast.Toast.setCloseButtonMarginRight",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_مارجينس": "pyqttoast.toast.Toast.setCloseButtonMargins",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_هيغت": "pyqttoast.toast.Toast.setCloseButtonHeight",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_ويدث": "pyqttoast.toast.Toast.setCloseButtonWidth",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_يكون": "pyqttoast.toast.Toast.setCloseButtonIcon",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_يكون_حجم": "pyqttoast.toast.Toast.setCloseButtonIconSize",
    "بيقتوست_توست_توست_ضبط_أغلق_بوتون_يكون_كولور": "pyqttoast.toast.Toast.setCloseButtonIconColor",
    "بيقتوست_توست_توست_ضبط_باكجراوند_كولور": "pyqttoast.toast.Toast.setBackgroundColor",
    "بيقتوست_توست_توست_ضبط_بوردير_راديوس": "pyqttoast.toast.Toast.setBorderRadius",
    "بيقتوست_توست_توست_ضبط_بوسيتيون": "pyqttoast.toast.Toast.setPosition",
    "بيقتوست_توست_توست_ضبط_بوسيتيون_ريلاتيف_إلى_ويدجيت": "pyqttoast.toast.Toast.setPositionRelativeToWidget",
    "بيقتوست_توست_توست_ضبط_تيتل": "pyqttoast.toast.Toast.setTitle",
    "بيقتوست_توست_توست_ضبط_تيتل_فونت": "pyqttoast.toast.Toast.setTitleFont",
    "بيقتوست_توست_توست_ضبط_تيتل_كولور": "pyqttoast.toast.Toast.setTitleColor",
    "بيقتوست_توست_توست_ضبط_ثابت_حجم": "pyqttoast.toast.Toast.setFixedSize",
    "بيقتوست_توست_توست_ضبط_ثابت_سكرين": "pyqttoast.toast.Toast.setFixedScreen",
    "بيقتوست_توست_توست_ضبط_ثابت_هيغت": "pyqttoast.toast.Toast.setFixedHeight",
    "بيقتوست_توست_توست_ضبط_ثابت_ويدث": "pyqttoast.toast.Toast.setFixedWidth",
    "بيقتوست_توست_توست_ضبط_دائماً_عند_مين_سكرين": "pyqttoast.toast.Toast.setAlwaysOnMainScreen",
    "بيقتوست_توست_توست_ضبط_دوراتيون": "pyqttoast.toast.Toast.setDuration",
    "بيقتوست_توست_توست_ضبط_دوراتيون_بار_كولور": "pyqttoast.toast.Toast.setDurationBarColor",
    "بيقتوست_توست_توست_ضبط_ريسيت_دوراتيون_عند_هوفير": "pyqttoast.toast.Toast.setResetDurationOnHover",
    "بيقتوست_توست_توست_ضبط_سباسينج": "pyqttoast.toast.Toast.setSpacing",
    "بيقتوست_توست_توست_ضبط_ستي_عند_توب": "pyqttoast.toast.Toast.setStayOnTop",
    "بيقتوست_توست_توست_ضبط_شو_أغلق_بوتون": "pyqttoast.toast.Toast.setShowCloseButton",
    "بيقتوست_توست_توست_ضبط_شو_دوراتيون_بار": "pyqttoast.toast.Toast.setShowDurationBar",
    "بيقتوست_توست_توست_ضبط_شو_يكون": "pyqttoast.toast.Toast.setShowIcon",
    "بيقتوست_توست_توست_ضبط_شو_يكون_سيباراتور": "pyqttoast.toast.Toast.setShowIconSeparator",
    "بيقتوست_توست_توست_ضبط_فاد_اوت_دوراتيون": "pyqttoast.toast.Toast.setFadeOutDuration",
    "بيقتوست_توست_توست_ضبط_فاد_ين_دوراتيون": "pyqttoast.toast.Toast.setFadeInDuration",
    "بيقتوست_توست_توست_ضبط_مارجين_بوتوم": "pyqttoast.toast.Toast.setMarginBottom",
    "بيقتوست_توست_توست_ضبط_مارجين_توب": "pyqttoast.toast.Toast.setMarginTop",
    "بيقتوست_توست_توست_ضبط_مارجين_يسار": "pyqttoast.toast.Toast.setMarginLeft",
    "بيقتوست_توست_توست_ضبط_مارجين_يمين": "pyqttoast.toast.Toast.setMarginRight",
    "بيقتوست_توست_توست_ضبط_مارجينس": "pyqttoast.toast.Toast.setMargins",
    "بيقتوست_توست_توست_ضبط_ماكسيموم_عند_سكرين": "pyqttoast.toast.Toast.setMaximumOnScreen",
    "بيقتوست_توست_توست_ضبط_موف_بوسيتيون_ويث_ويدجيت": "pyqttoast.toast.Toast.setMovePositionWithWidget",
    "بيقتوست_توست_توست_ضبط_نص": "pyqttoast.toast.Toast.setText",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_سباسينج": "pyqttoast.toast.Toast.setTextSectionSpacing",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_مارجين_بوتوم": "pyqttoast.toast.Toast.setTextSectionMarginBottom",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_مارجين_توب": "pyqttoast.toast.Toast.setTextSectionMarginTop",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_مارجين_يسار": "pyqttoast.toast.Toast.setTextSectionMarginLeft",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_مارجين_يمين": "pyqttoast.toast.Toast.setTextSectionMarginRight",
    "بيقتوست_توست_توست_ضبط_نص_سيكتيون_مارجينس": "pyqttoast.toast.Toast.setTextSectionMargins",
    "بيقتوست_توست_توست_ضبط_نص_فونت": "pyqttoast.toast.Toast.setTextFont",
    "بيقتوست_توست_توست_ضبط_نص_كولور": "pyqttoast.toast.Toast.setTextColor",
    "بيقتوست_توست_توست_ضبط_وفسيت": "pyqttoast.toast.Toast.setOffset",
    "بيقتوست_توست_توست_ضبط_وفسيت_X": "pyqttoast.toast.Toast.setOffsetX",
    "بيقتوست_توست_توست_ضبط_وفسيت_Y": "pyqttoast.toast.Toast.setOffsetY",
    "بيقتوست_توست_توست_ضبط_يكون": "pyqttoast.toast.Toast.setIcon",
    "بيقتوست_توست_توست_ضبط_يكون_حجم": "pyqttoast.toast.Toast.setIconSize",
    "بيقتوست_توست_توست_ضبط_يكون_سيباراتور_كولور": "pyqttoast.toast.Toast.setIconSeparatorColor",
    "بيقتوست_توست_توست_ضبط_يكون_سيباراتور_ويدث": "pyqttoast.toast.Toast.setIconSeparatorWidth",
    "بيقتوست_توست_توست_ضبط_يكون_سيكتيون_مارجين_بوتوم": "pyqttoast.toast.Toast.setIconSectionMarginBottom",
    "بيقتوست_توست_توست_ضبط_يكون_سيكتيون_مارجين_توب": "pyqttoast.toast.Toast.setIconSectionMarginTop",
    "بيقتوست_توست_توست_ضبط_يكون_سيكتيون_مارجين_يسار": "pyqttoast.toast.Toast.setIconSectionMarginLeft",
    "بيقتوست_توست_توست_ضبط_يكون_سيكتيون_مارجين_يمين": "pyqttoast.toast.Toast.setIconSectionMarginRight",
    "بيقتوست_توست_توست_ضبط_يكون_سيكتيون_مارجينس": "pyqttoast.toast.Toast.setIconSectionMargins",
    "بيقتوست_توست_توست_ضبط_يكون_كولور": "pyqttoast.toast.Toast.setIconColor",
    "بيقتوست_توست_توست_ضبط_يكون_مارجين_بوتوم": "pyqttoast.toast.Toast.setIconMarginBottom",
    "بيقتوست_توست_توست_ضبط_يكون_مارجين_توب": "pyqttoast.toast.Toast.setIconMarginTop",
    "بيقتوست_توست_توست_ضبط_يكون_مارجين_يسار": "pyqttoast.toast.Toast.setIconMarginLeft",
    "بيقتوست_توست_توست_ضبط_يكون_مارجين_يمين": "pyqttoast.toast.Toast.setIconMarginRight",
    "بيقتوست_توست_توست_ضبط_يكون_مارجينس": "pyqttoast.toast.Toast.setIconMargins",
    "بيقتوست_توست_توست_كلوسيد": "pyqttoast.toast.Toast.closed",
    "بيقتوست_توست_توست_ليف_يفينت": "pyqttoast.toast.Toast.leaveEvent",
    "بيقتوست_توست_توست_هل_دائماً_عند_مين_سكرين": "pyqttoast.toast.Toast.isAlwaysOnMainScreen",
    "بيقتوست_توست_توست_هل_ريسيت_دوراتيون_عند_هوفير": "pyqttoast.toast.Toast.isResetDurationOnHover",
    "بيقتوست_توست_توست_هل_ستي_عند_توب": "pyqttoast.toast.Toast.isStayOnTop",
    "بيقتوست_توست_توست_هل_شو_أغلق_بوتون": "pyqttoast.toast.Toast.isShowCloseButton",
    "بيقتوست_توست_توست_هل_شو_دوراتيون_بار": "pyqttoast.toast.Toast.isShowDurationBar",
    "بيقتوست_توست_توست_هل_شو_يكون": "pyqttoast.toast.Toast.isShowIcon",
    "بيقتوست_توست_توست_هل_شو_يكون_سيباراتور": "pyqttoast.toast.Toast.isShowIconSeparator",
    "بيقتوست_توست_توست_هل_موف_بوسيتيون_ويث_ويدجيت": "pyqttoast.toast.Toast.isMovePositionWithWidget",
    "بيقتوست_توست_توست_هيد": "pyqttoast.toast.Toast.hide",
    "بيقتوست_توست_توست_يفينت_صفّي": "pyqttoast.toast.Toast.eventFilter",
    "بيقتوست_توست_توست_ينتير_يفينت": "pyqttoast.toast.Toast.enterEvent",
    "بيقتوست_توست_ينومس_توست_بريسيت": "pyqttoast.toast_enums.ToastPreset",
    "بيقتوست_توست_ينومس_توست_بوتون_اليجنمينت": "pyqttoast.toast_enums.ToastButtonAlignment",
    "بيقتوست_توست_ينومس_توست_بوسيتيون": "pyqttoast.toast_enums.ToastPosition",
    "بيقتوست_توست_ينومس_توست_يكون": "pyqttoast.toast_enums.ToastIcon",
    "بيقتوست_هوكس_جلب_هوك_ديرس": "pyqttoast.hooks.get_hook_dirs",
    "بيقتوست_وتيلس_وتيلس": "pyqttoast.utils.Utils",
    "بيقتوست_وتيلس_وتيلس_جلب_بارينتس": "pyqttoast.utils.Utils.get_parents",
    "بيقتوست_وتيلس_وتيلس_جلب_توب_ليفيل_بارينت": "pyqttoast.utils.Utils.get_top_level_parent",
    "بيقتوست_وتيلس_وتيلس_جلب_كورينت_ديريكتوري": "pyqttoast.utils.Utils.get_current_directory",
    "بيقتوست_يكون_وتيلس_يكون_وتيلس": "pyqttoast.icon_utils.IconUtils",
    "بيقتوست_يكون_وتيلس_يكون_وتيلس_جلب_يكون_فروم_ينوم": "pyqttoast.icon_utils.IconUtils.get_icon_from_enum",
    "بيقتوست_يكون_وتيلس_يكون_وتيلس_ريكولور_يماج": "pyqttoast.icon_utils.IconUtils.recolor_image",
}

PYQT_TOAST_NOTIFICATION_CONSTS = {
    "بيقتوست_توست_DROP_شادو_SIZE": "pyqttoast.toast.DROP_SHADOW_SIZE",
    "بيقتوست_توست_حدّث_بوسيتيون_دوراتيون": "pyqttoast.toast.UPDATE_POSITION_DURATION",
    "بيقتوست_توست_دوراتيون_BAR_حدّث_ينتيرفال": "pyqttoast.toast.DURATION_BAR_UPDATE_INTERVAL",
    "بيقتوست_كونستانتس_DROP_شادو_SIZE": "pyqttoast.constants.DROP_SHADOW_SIZE",
    "بيقتوست_كونستانتس_حدّث_بوسيتيون_دوراتيون": "pyqttoast.constants.UPDATE_POSITION_DURATION",
    "بيقتوست_كونستانتس_دوراتيون_BAR_حدّث_ينتيرفال": "pyqttoast.constants.DURATION_BAR_UPDATE_INTERVAL",
}

IMPORT_MODULES = ['pyqttoast', 'pyqttoast.constants', 'pyqttoast.drop_shadow', 'pyqttoast.hooks', 'pyqttoast.icon_utils', 'pyqttoast.toast', 'pyqttoast.toast_enums', 'pyqttoast.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyqttoast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYQT_TOAST_NOTIFICATION_HELP = [
    "# pyqt_toast_notification - مكتبة pyqttoast للغة APL",
]

_PYQT_TOAST_NOTIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyqt_toast_notification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYQT_TOAST_NOTIFICATION_CONSTS:
        return PYQT_TOAST_NOTIFICATION_CONSTS[word]
    if word in PYQT_TOAST_NOTIFICATION_FUNCS:
        return PYQT_TOAST_NOTIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYQT_TOAST_NOTIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYQT_TOAST_NOTIFICATION_TOKEN.sub(_pyqt_toast_notification_replace, text)
