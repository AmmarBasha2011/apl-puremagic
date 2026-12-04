"""مولّد تلقائياً — مكتبة puremagic لـ APL.

مكتبة puremagic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية puremagic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUREMAGIC_FUNCS = {
    "بوريماجيك_مين_بور_خطأ": "puremagic.main.PureError",
    "بوريماجيك_مين_بور_ماجيك": "puremagic.main.PureMagic",
    "بوريماجيك_مين_بور_ماجيك_ويث_كونفيدينك": "puremagic.main.PureMagicWithConfidence",
    "بوريماجيك_مين_فروم_تدفق": "puremagic.main.from_stream",
    "بوريماجيك_مين_فروم_ملف": "puremagic.main.from_file",
    "بوريماجيك_مين_فروم_نص": "puremagic.main.from_string",
    "بوريماجيك_مين_كوماند_سطر_ينتري": "puremagic.main.command_line_entry",
    "بوريماجيك_مين_ماجيك_تدفق": "puremagic.main.magic_stream",
    "بوريماجيك_مين_ماجيك_ملف": "puremagic.main.magic_file",
    "بوريماجيك_مين_ماجيك_نص": "puremagic.main.magic_string",
    "بوريماجيك_مين_وهات": "puremagic.main.what",
    "بوريماجيك_مين_يكست_فروم_فيلينام": "puremagic.main.ext_from_filename",
}

PUREMAGIC_CONSTS = {
}

IMPORT_MODULES = ['puremagic', 'puremagic.main']
IMPORT_CHECK = r"(?<![\w.])(?:puremagic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUREMAGIC_HELP = [
    "# puremagic - مكتبة puremagic للغة APL",
]

_PUREMAGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _puremagic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUREMAGIC_CONSTS:
        return PUREMAGIC_CONSTS[word]
    if word in PUREMAGIC_FUNCS:
        return PUREMAGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUREMAGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUREMAGIC_TOKEN.sub(_puremagic_replace, text)
