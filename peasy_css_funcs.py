"""مولّد تلقائياً — مكتبة peasy_css لـ APL.

مكتبة peasy_css للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peasy_css، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEASY_CSS_FUNCS = {
    "بيسي_كس_ابي_بيسي_كس_API": "peasy_css.api.PeasyCssAPI",
    "بيسي_كس_ابي_بيسي_كس_API_جلب_تول": "peasy_css.api.PeasyCssAPI.get_tool",
    "بيسي_كس_ابي_بيسي_كس_API_جلب_جلوساري_تيرم": "peasy_css.api.PeasyCssAPI.get_glossary_term",
    "بيسي_كس_ابي_بيسي_كس_API_جلب_جويد": "peasy_css.api.PeasyCssAPI.get_guide",
    "بيسي_كس_ابي_بيسي_كس_API_جلب_فورمات": "peasy_css.api.PeasyCssAPI.get_format",
    "بيسي_كس_ابي_بيسي_كس_API_سيرتش": "peasy_css.api.PeasyCssAPI.search",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_تولس": "peasy_css.api.PeasyCssAPI.list_tools",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_جلوساري": "peasy_css.api.PeasyCssAPI.list_glossary",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_جويديس": "peasy_css.api.PeasyCssAPI.list_guides",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_سيتيس": "peasy_css.api.PeasyCssAPI.list_sites",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_فورماتس": "peasy_css.api.PeasyCssAPI.list_formats",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_كاتيجوريس": "peasy_css.api.PeasyCssAPI.list_categories",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_كونفيرسيونس": "peasy_css.api.PeasyCssAPI.list_conversions",
    "بيسي_كس_ابي_بيسي_كس_API_قائمة_وس_كاسيس": "peasy_css.api.PeasyCssAPI.list_use_cases",
    "بيسي_كس_ابي_بيسي_كس_API_وبينابي_سبيك": "peasy_css.api.PeasyCssAPI.openapi_spec",
    "بيسي_كس_كلي_بوردير_راديوس_كمد": "peasy_css.cli.border_radius_cmd",
    "بيسي_كس_كلي_جرادينت_كمد": "peasy_css.cli.gradient_cmd",
    "بيسي_كس_كلي_جريد_كمد": "peasy_css.cli.grid_cmd",
    "بيسي_كس_كلي_جلاس_كمد": "peasy_css.cli.glass_cmd",
    "بيسي_كس_كلي_شادو_كمد": "peasy_css.cli.shadow_cmd",
    "بيسي_كس_كلي_فليكسبوكس_كمد": "peasy_css.cli.flexbox_cmd",
    "بيسي_كس_كلي_قيّد_كمد": "peasy_css.cli.clamp_cmd",
    "بيسي_كس_ينجين_اسبيكت_راتيو": "peasy_css.engine.aspect_ratio",
    "بيسي_كس_ينجين_اسبيكت_راتيو_كس": "peasy_css.engine.aspect_ratio_css",
    "بيسي_كس_ينجين_انيماتيون": "peasy_css.engine.animation",
    "بيسي_كس_ينجين_انيماتيون_كس": "peasy_css.engine.animation_css",
    "بيسي_كس_ينجين_بوردير_راديوس": "peasy_css.engine.border_radius",
    "بيسي_كس_ينجين_بوردير_راديوس_كس": "peasy_css.engine.border_radius_css",
    "بيسي_كس_ينجين_بوكس_شادو": "peasy_css.engine.box_shadow",
    "بيسي_كس_ينجين_بوكس_شادو_كس": "peasy_css.engine.box_shadow_css",
    "بيسي_كس_ينجين_ترانسفورم": "peasy_css.engine.transform",
    "بيسي_كس_ينجين_ترانسفورم_كس": "peasy_css.engine.transform_css",
    "بيسي_كس_ينجين_ترانسيتيون": "peasy_css.engine.transition",
    "بيسي_كس_ينجين_ترانسيتيون_كس": "peasy_css.engine.transition_css",
    "بيسي_كس_ينجين_تيبوجرافي": "peasy_css.engine.typography",
    "بيسي_كس_ينجين_تيبوجرافي_كس": "peasy_css.engine.typography_css",
    "بيسي_كس_ينجين_جرادينت": "peasy_css.engine.gradient",
    "بيسي_كس_ينجين_جرادينت_كس": "peasy_css.engine.gradient_css",
    "بيسي_كس_ينجين_جريد": "peasy_css.engine.grid",
    "بيسي_كس_ينجين_جريد_تيمبلات": "peasy_css.engine.GridTemplate",
    "بيسي_كس_ينجين_جريد_كس": "peasy_css.engine.grid_css",
    "بيسي_كس_ينجين_جلاسمورفيسم": "peasy_css.engine.glassmorphism",
    "بيسي_كس_ينجين_جلاسمورفيسم_كس": "peasy_css.engine.glassmorphism_css",
    "بيسي_كس_ينجين_شادو": "peasy_css.engine.Shadow",
    "بيسي_كس_ينجين_صفّي_كس": "peasy_css.engine.filter_css",
    "بيسي_كس_ينجين_فليكسبوكس": "peasy_css.engine.flexbox",
    "بيسي_كس_ينجين_فليكسبوكس_كس": "peasy_css.engine.flexbox_css",
    "بيسي_كس_ينجين_قيّد": "peasy_css.engine.clamp",
    "بيسي_كس_ينجين_قيّد_فونت_كس": "peasy_css.engine.clamp_font_css",
    "بيسي_كس_ينجين_كس_صفّي": "peasy_css.engine.css_filter",
    "بيسي_كس_ينجين_كولور_إيقاف": "peasy_css.engine.ColorStop",
    "بيسي_كس_ينجين_كيفرام": "peasy_css.engine.Keyframe",
    "بيسي_كس_ينجين_كيفراميس": "peasy_css.engine.keyframes",
    "بيسي_كس_ينجين_ميديا_كويري": "peasy_css.engine.media_query",
    "بيسي_كس_ينجين_نص_شادو": "peasy_css.engine.text_shadow",
    "بيسي_كس_ينجين_نص_شادو_كس": "peasy_css.engine.text_shadow_css",
}

PEASY_CSS_CONSTS = {
}

IMPORT_MODULES = ['peasy_css', 'peasy_css.api', 'peasy_css.cli', 'peasy_css.engine']
IMPORT_CHECK = r"(?<![\w.])(?:peasy_css)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEASY_CSS_HELP = [
    "# peasy_css - مكتبة peasy_css للغة APL",
]

_PEASY_CSS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peasy_css_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEASY_CSS_CONSTS:
        return PEASY_CSS_CONSTS[word]
    if word in PEASY_CSS_FUNCS:
        return PEASY_CSS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEASY_CSS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEASY_CSS_TOKEN.sub(_peasy_css_replace, text)
