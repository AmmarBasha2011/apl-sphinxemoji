"""مولّد تلقائياً — مكتبة sphinxemoji لـ APL.

مكتبة sphinxemoji للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinxemoji، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINXEMOJI_FUNCS = {
    "مكتبة_سفينكسيموجي_انسخ_اسيت_فيليس": "sphinxemoji.sphinxemoji.copy_asset_files",
    "مكتبة_سفينكسيموجي_حمّل_يموجي_كوديس": "sphinxemoji.sphinxemoji.load_emoji_codes",
    "مكتبة_سفينكسيموجي_سيتوب": "sphinxemoji.sphinxemoji.setup",
    "مكتبة_سفينكسيموجي_يموجي_سوبستيتوتيونس": "sphinxemoji.sphinxemoji.EmojiSubstitutions",
    "مكتبة_سفينكسيموجي_يموجي_سوبستيتوتيونس_ابلي": "sphinxemoji.sphinxemoji.EmojiSubstitutions.apply",
    "مكتبة_وتيلس_جلب_جويبيكسيلس": "sphinxemoji.utils.get_joypixels",
    "مكتبة_وتيلس_جلب_جيموجيون": "sphinxemoji.utils.get_gemojione",
    "مكتبة_وتيلس_حدّث_كوديس": "sphinxemoji.utils.update_codes",
}

SPHINXEMOJI_CONSTS = {
}

IMPORT_MODULES = ['sphinxemoji', 'sphinxemoji.sphinxemoji', 'sphinxemoji.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sphinxemoji)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINXEMOJI_HELP = [
    "# sphinxemoji - مكتبة sphinxemoji للغة APL",
]

_SPHINXEMOJI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinxemoji_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINXEMOJI_CONSTS:
        return SPHINXEMOJI_CONSTS[word]
    if word in SPHINXEMOJI_FUNCS:
        return SPHINXEMOJI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINXEMOJI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINXEMOJI_TOKEN.sub(_sphinxemoji_replace, text)
