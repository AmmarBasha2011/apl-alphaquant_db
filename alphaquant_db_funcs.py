"""مولّد تلقائياً — مكتبة alphaquant_db لـ APL.

مكتبة alphaquant_db للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alphaquant_db، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALPHAQUANT_DB_FUNCS = {
    "مكتبة_كلينت_الفا_كوانت_DB": "alphaquant_db.client.AlphaQuantDB",
    "مكتبة_كلينت_الفا_كوانت_DB_أغلق": "alphaquant_db.client.AlphaQuantDB.close",
    "مكتبة_كلينت_الفا_كوانت_DB_جلب_ميرجيد_فينانسيالس": "alphaquant_db.client.AlphaQuantDB.get_merged_financials",
    "مكتبة_كلينت_الفا_كوانت_DB_كونيكت": "alphaquant_db.client.AlphaQuantDB.connect",
    "مكتبة_وتيلس_DB_وتيلس": "alphaquant_db.utils.DBUtils",
}

ALPHAQUANT_DB_CONSTS = {
}

IMPORT_MODULES = ['alphaquant_db', 'alphaquant_db.client', 'alphaquant_db.utils']
IMPORT_CHECK = r"(?<![\w.])(?:alphaquant_db)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALPHAQUANT_DB_HELP = [
    "# alphaquant_db - مكتبة alphaquant_db للغة APL",
]

_ALPHAQUANT_DB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alphaquant_db_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALPHAQUANT_DB_CONSTS:
        return ALPHAQUANT_DB_CONSTS[word]
    if word in ALPHAQUANT_DB_FUNCS:
        return ALPHAQUANT_DB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALPHAQUANT_DB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALPHAQUANT_DB_TOKEN.sub(_alphaquant_db_replace, text)
