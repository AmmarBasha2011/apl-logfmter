"""مولّد تلقائياً — مكتبة logfmter لـ APL.

مكتبة logfmter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logfmter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGFMTER_FUNCS = {
    "لوجفمتير_فورماتير_لوجفمتير": "logfmter.formatter.Logfmter",
    "لوجفمتير_فورماتير_لوجفمتير_جلب_يكسترا": "logfmter.formatter.Logfmter.get_extra",
    "لوجفمتير_فورماتير_لوجفمتير_سطّح_قاموس": "logfmter.formatter.Logfmter.flatten_dict",
    "لوجفمتير_فورماتير_لوجفمتير_فورمات": "logfmter.formatter.Logfmter.format",
    "لوجفمتير_فورماتير_لوجفمتير_فورمات_بارامس": "logfmter.formatter.Logfmter.format_params",
    "لوجفمتير_فورماتير_لوجفمتير_فورمات_قيمة": "logfmter.formatter.Logfmter.format_value",
    "لوجفمتير_فورماتير_لوجفمتير_فورمات_نص": "logfmter.formatter.Logfmter.format_string",
    "لوجفمتير_فورماتير_لوجفمتير_نورماليز_مفتاح": "logfmter.formatter.Logfmter.normalize_key",
}

LOGFMTER_CONSTS = {
}

IMPORT_MODULES = ['logfmter', 'logfmter.formatter']
IMPORT_CHECK = r"(?<![\w.])(?:logfmter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGFMTER_HELP = [
    "# logfmter - مكتبة logfmter للغة APL",
]

_LOGFMTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logfmter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGFMTER_CONSTS:
        return LOGFMTER_CONSTS[word]
    if word in LOGFMTER_FUNCS:
        return LOGFMTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGFMTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGFMTER_TOKEN.sub(_logfmter_replace, text)
