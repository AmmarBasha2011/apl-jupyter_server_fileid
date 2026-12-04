"""مولّد تلقائياً — مكتبة jupyter_server_fileid لـ APL.

مكتبة jupyter_server_fileid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_server_fileid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_SERVER_FILEID_FUNCS = {
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير": "jupyter_server_fileid.manager.BaseFileIdManager",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_احذف": "jupyter_server_fileid.manager.BaseFileIdManager.delete",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_انسخ": "jupyter_server_fileid.manager.BaseFileIdManager.copy",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_جلب_مسار": "jupyter_server_fileid.manager.BaseFileIdManager.get_path",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_جلب_هاندليرس_حسب_اكتيون": "jupyter_server_fileid.manager.BaseFileIdManager.get_handlers_by_action",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_جلب_يد": "jupyter_server_fileid.manager.BaseFileIdManager.get_id",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_ساف": "jupyter_server_fileid.manager.BaseFileIdManager.save",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_فهرس": "jupyter_server_fileid.manager.BaseFileIdManager.index",
    "جوبيتير_سيرفير_فيليد_ماناجير_أساس_ملف_يد_ماناجير_موف": "jupyter_server_fileid.manager.BaseFileIdManager.move",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير": "jupyter_server_fileid.manager.ArbitraryFileIdManager",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_احذف": "jupyter_server_fileid.manager.ArbitraryFileIdManager.delete",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_انسخ": "jupyter_server_fileid.manager.ArbitraryFileIdManager.copy",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_جلب_مسار": "jupyter_server_fileid.manager.ArbitraryFileIdManager.get_path",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_جلب_هاندليرس_حسب_اكتيون": "jupyter_server_fileid.manager.ArbitraryFileIdManager.get_handlers_by_action",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_جلب_يد": "jupyter_server_fileid.manager.ArbitraryFileIdManager.get_id",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_ساف": "jupyter_server_fileid.manager.ArbitraryFileIdManager.save",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_فهرس": "jupyter_server_fileid.manager.ArbitraryFileIdManager.index",
    "جوبيتير_سيرفير_فيليد_ماناجير_اربيتراري_ملف_يد_ماناجير_موف": "jupyter_server_fileid.manager.ArbitraryFileIdManager.move",
    "جوبيتير_سيرفير_فيليد_ماناجير_حالة_ستروكت": "jupyter_server_fileid.manager.StatStruct",
    "جوبيتير_سيرفير_فيليد_ماناجير_سجل": "jupyter_server_fileid.manager.log",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير": "jupyter_server_fileid.manager.LocalFileIdManager",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_احذف": "jupyter_server_fileid.manager.LocalFileIdManager.delete",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_انسخ": "jupyter_server_fileid.manager.LocalFileIdManager.copy",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_جلب_مسار": "jupyter_server_fileid.manager.LocalFileIdManager.get_path",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_جلب_هاندليرس_حسب_اكتيون": "jupyter_server_fileid.manager.LocalFileIdManager.get_handlers_by_action",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_جلب_يد": "jupyter_server_fileid.manager.LocalFileIdManager.get_id",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_ساف": "jupyter_server_fileid.manager.LocalFileIdManager.save",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_فهرس": "jupyter_server_fileid.manager.LocalFileIdManager.index",
    "جوبيتير_سيرفير_فيليد_ماناجير_لوكال_ملف_يد_ماناجير_موف": "jupyter_server_fileid.manager.LocalFileIdManager.move",
    "جوبيتير_سيرفير_فيليد_ماناجير_ملف_يد_ماناجير_ميتا": "jupyter_server_fileid.manager.FileIdManagerMeta",
    "جوبيتير_سيرفير_فيليد_هاندلير_أساس_هاندلير": "jupyter_server_fileid.handler.BaseHandler",
    "جوبيتير_سيرفير_فيليد_هاندلير_ملف_ID_هاندلير": "jupyter_server_fileid.handler.FileIDHandler",
    "جوبيتير_سيرفير_فيليد_هاندلير_ملف_ID_هاندلير_جلب": "jupyter_server_fileid.handler.FileIDHandler.get",
    "جوبيتير_سيرفير_فيليد_هاندلير_ملف_مسار_هاندلير": "jupyter_server_fileid.handler.FilePathHandler",
    "جوبيتير_سيرفير_فيليد_هاندلير_ملف_مسار_هاندلير_جلب": "jupyter_server_fileid.handler.FilePathHandler.get",
    "جوبيتير_سيرفير_فيليد_يكستينسيون_ملف_يد_يكستينسيون": "jupyter_server_fileid.extension.FileIdExtension",
    "جوبيتير_سيرفير_فيليد_يكستينسيون_ملف_يد_يكستينسيون_ينيتياليز_سيتينجس": "jupyter_server_fileid.extension.FileIdExtension.initialize_settings",
    "جوبيتير_سيرفير_فيليد_يكستينسيون_ملف_يد_يكستينسيون_ينيتياليز_يفينت_ليستينيرس": "jupyter_server_fileid.extension.FileIdExtension.initialize_event_listeners",
}

JUPYTER_SERVER_FILEID_CONSTS = {
}

IMPORT_MODULES = ['jupyter_server_fileid', 'jupyter_server_fileid.extension', 'jupyter_server_fileid.handler', 'jupyter_server_fileid.manager']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_server_fileid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_SERVER_FILEID_HELP = [
    "# jupyter_server_fileid - مكتبة jupyter_server_fileid للغة APL",
]

_JUPYTER_SERVER_FILEID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_server_fileid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_SERVER_FILEID_CONSTS:
        return JUPYTER_SERVER_FILEID_CONSTS[word]
    if word in JUPYTER_SERVER_FILEID_FUNCS:
        return JUPYTER_SERVER_FILEID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_SERVER_FILEID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_SERVER_FILEID_TOKEN.sub(_jupyter_server_fileid_replace, text)
