"""مولّد تلقائياً — مكتبة pywgb لـ APL.

مكتبة pywgb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywgb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWGB_FUNCS = {
    "بيوجب_بوت_تيمبلات_كارد_نص_نص_كارد_بوت": "pywgb.bot.template_card.text.TextCardBot",
    "بيوجب_بوت_تيمبلات_كارد_نيوس_نيوس_كارد_بوت": "pywgb.bot.template_card.news.NewsCardBot",
    "بيوجب_بوت_فويك_فويك_بوت": "pywgb.bot.voice.VoiceBot",
    "بيوجب_بوت_ماركدون_ماركدون_بوت": "pywgb.bot.markdown.MarkdownBot",
    "بيوجب_بوت_ماركدون_ماركدون_بوت_V_2": "pywgb.bot.markdown.MarkdownBotV2",
    "بيوجب_بوت_ماركدون_ماركدون_بوت_V_2_قائمة_2_تابل": "pywgb.bot.markdown.MarkdownBotV2.list2table",
    "بيوجب_بوت_ماركدون_ماركدون_بوت_جري": "pywgb.bot.markdown.MarkdownBot.gray",
    "بيوجب_بوت_ماركدون_ماركدون_بوت_جرين": "pywgb.bot.markdown.MarkdownBot.green",
    "بيوجب_بوت_ماركدون_ماركدون_بوت_ورانج": "pywgb.bot.markdown.MarkdownBot.orange",
    "بيوجب_بوت_ملف_ملف_بوت": "pywgb.bot.file.FileBot",
    "بيوجب_بوت_نص_تشيك_ارجس": "pywgb.bot.text.check_args",
    "بيوجب_بوت_نص_نص_بوت": "pywgb.bot.text.TextBot",
    "بيوجب_بوت_نيوس_نيوس_بوت": "pywgb.bot.news.NewsBot",
    "بيوجب_بوت_يماج_يماج_بوت": "pywgb.bot.image.ImageBot",
}

PYWGB_CONSTS = {
}

IMPORT_MODULES = ['pywgb', 'pywgb.bot.file', 'pywgb.bot.image', 'pywgb.bot.markdown', 'pywgb.bot.news', 'pywgb.bot.template_card.news', 'pywgb.bot.template_card.text', 'pywgb.bot.text', 'pywgb.bot.voice']
IMPORT_CHECK = r"(?<![\w.])(?:pywgb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWGB_HELP = [
    "# pywgb - مكتبة pywgb للغة APL",
]

_PYWGB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywgb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWGB_CONSTS:
        return PYWGB_CONSTS[word]
    if word in PYWGB_FUNCS:
        return PYWGB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWGB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWGB_TOKEN.sub(_pywgb_replace, text)
