"""مولّد تلقائياً — مكتبة waiter لـ APL.

مكتبة waiter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية waiter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WAITER_FUNCS = {
    "ويتير_أول": "waiter.first",
    "ويتير_إحصاءات": "waiter.Stats",
    "ويتير_إحصاءات_أضف": "waiter.Stats.add",
    "ويتير_بارتيال": "waiter.partial",
    "ويتير_ريتير": "waiter.reiter",
    "ويتير_سوبريس": "waiter.suppress",
    "ويتير_فيبوناكسي": "waiter.fibonacci",
    "ويتير_مجمّع": "waiter.grouped",
    "ويتير_ويتير": "waiter.waiter",
    "ويتير_ويتير_أسّي": "waiter.waiter.exponential",
    "ويتير_ويتير_إعادة_محاولة": "waiter.waiter.retry",
    "ويتير_ويتير_ابول": "waiter.waiter.apoll",
    "ويتير_ويتير_اريبيت": "waiter.waiter.arepeat",
    "ويتير_ويتير_اريتري": "waiter.waiter.aretry",
    "ويتير_ويتير_بول": "waiter.waiter.poll",
    "ويتير_ويتير_بولينج": "waiter.waiter.polling",
    "ويتير_ويتير_تدفق": "waiter.waiter.stream",
    "ويتير_ويتير_ثروتل": "waiter.waiter.throttle",
    "ويتير_ويتير_راكم": "waiter.waiter.accumulate",
    "ويتير_ويتير_ريبيتينج": "waiter.waiter.repeating",
    "ويتير_ويتير_ريترينج": "waiter.waiter.retrying",
    "ويتير_ويتير_سوبريسيد": "waiter.waiter.suppressed",
    "ويتير_ويتير_طبّق": "waiter.waiter.map",
    "ويتير_ويتير_عدد": "waiter.waiter.count",
    "ويتير_ويتير_عشوائي": "waiter.waiter.random",
    "ويتير_ويتير_فيبوناكسي": "waiter.waiter.fibonacci",
    "ويتير_ويتير_فيلتيريد": "waiter.waiter.filtered",
    "ويتير_ويتير_كثير_حدود": "waiter.waiter.polynomial",
    "ويتير_ويتير_كرر": "waiter.waiter.repeat",
    "ويتير_ويتير_كلون": "waiter.waiter.clone",
}

WAITER_CONSTS = {
}

IMPORT_MODULES = ['waiter']
IMPORT_CHECK = r"(?<![\w.])(?:waiter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WAITER_HELP = [
    "# waiter - مكتبة waiter للغة APL",
]

_WAITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _waiter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WAITER_CONSTS:
        return WAITER_CONSTS[word]
    if word in WAITER_FUNCS:
        return WAITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WAITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WAITER_TOKEN.sub(_waiter_replace, text)
