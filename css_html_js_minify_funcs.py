"""مولّد تلقائياً — مكتبة css_html_js_minify لـ APL.

مكتبة css_html_js_minify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية css_html_js_minify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CSS_HTML_JS_MINIFY_FUNCS = {
    "كس_هتمل_جس_مينيفي_جس_مينيفير_احذف_كومينتيد_أسطر": "css_html_js_minify.js_minifier.remove_commented_lines",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_جافاسكريبت_مينيفي": "css_html_js_minify.js_minifier.JavascriptMinify",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_جافاسكريبت_مينيفي_مينيفي": "css_html_js_minify.js_minifier.JavascriptMinify.minify",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_جس_مينيفي": "css_html_js_minify.js_minifier.js_minify",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_جس_مينيفي_كيب_كومينتس": "css_html_js_minify.js_minifier.js_minify_keep_comments",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_سيمبل_ريبلاسير_جس": "css_html_js_minify.js_minifier.simple_replacer_js",
    "كس_هتمل_جس_مينيفي_جس_مينيفير_فورك_سينجل_سطر_جس": "css_html_js_minify.js_minifier.force_single_line_js",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_أضف_ينكودينج": "css_html_js_minify.css_minifier.add_encoding",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_احذف_كومينتس": "css_html_js_minify.css_minifier.remove_comments",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_احذف_ورل_كوتيس": "css_html_js_minify.css_minifier.remove_url_quotes",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_احذف_ونيسيساري_سيميكولونس": "css_html_js_minify.css_minifier.remove_unnecessary_semicolons",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_احذف_ونيسيساري_وهيتيسباك": "css_html_js_minify.css_minifier.remove_unnecessary_whitespace",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_احذف_يمبتي_روليس": "css_html_js_minify.css_minifier.remove_empty_rules",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_رتّب_بروبيرتيس": "css_html_js_minify.css_minifier.sort_properties",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_ريستور_نيديد_سباك": "css_html_js_minify.css_minifier.restore_needed_space",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كس_مينيفي": "css_html_js_minify.css_minifier.css_minify",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_بوردير_لاشيء": "css_html_js_minify.css_minifier.condense_border_none",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_زيرو_ونيتس": "css_html_js_minify.css_minifier.condense_zero_units",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_ستد_ناميد_كولورس": "css_html_js_minify.css_minifier.condense_std_named_colors",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_سيميكولونس": "css_html_js_minify.css_minifier.condense_semicolons",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_فلوتينج_بوينتس": "css_html_js_minify.css_minifier.condense_floating_points",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_فونت_ويغت": "css_html_js_minify.css_minifier.condense_font_weight",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_كسترا_ناميد_كولورس": "css_html_js_minify.css_minifier.condense_xtra_named_colors",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_مولتيديمينسيونال_زيروس": "css_html_js_minify.css_minifier.condense_multidimensional_zeros",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_هيكس_كولورس": "css_html_js_minify.css_minifier.condense_hex_colors",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_كوندينس_وهيتيسباك": "css_html_js_minify.css_minifier.condense_whitespace",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_نورماليز_رجب_كولورس_إلى_هيكس": "css_html_js_minify.css_minifier.normalize_rgb_colors_to_hex",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_وراب_كس_أسطر": "css_html_js_minify.css_minifier.wrap_css_lines",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_ونكوت_سيليكتورس": "css_html_js_minify.css_minifier.unquote_selectors",
    "كس_هتمل_جس_مينيفي_مينيفي_بروسيس_سينجل_جس_ملف": "css_html_js_minify.minify.process_single_js_file",
    "كس_هتمل_جس_مينيفي_مينيفي_بروسيس_سينجل_كس_ملف": "css_html_js_minify.minify.process_single_css_file",
    "كس_هتمل_جس_مينيفي_مينيفي_بروسيس_سينجل_هتمل_ملف": "css_html_js_minify.minify.process_single_html_file",
    "كس_هتمل_جس_مينيفي_مينيفي_بروسيس_مولتيبل_فيليس": "css_html_js_minify.minify.process_multiple_files",
    "كس_هتمل_جس_مينيفي_مينيفي_بريفيكسير_يكستينسيونير": "css_html_js_minify.minify.prefixer_extensioner",
    "كس_هتمل_جس_مينيفي_مينيفي_ماك_ارجومينتس_بارسير": "css_html_js_minify.minify.make_arguments_parser",
    "كس_هتمل_جس_مينيفي_مينيفي_مين": "css_html_js_minify.minify.main",
    "كس_هتمل_جس_مينيفي_مينيفي_والك_2_قائمة": "css_html_js_minify.minify.walk2list",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_احذف_هتمل_كومينتس": "css_html_js_minify.html_minifier.remove_html_comments",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_راوتاج": "css_html_js_minify.html_minifier.rawtag",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_كلين_ونيديد_هتمل_تاجس": "css_html_js_minify.html_minifier.clean_unneeded_html_tags",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_كوندينس_ستيل": "css_html_js_minify.html_minifier.condense_style",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_كوندينس_سكريبت": "css_html_js_minify.html_minifier.condense_script",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_كوندينس_هتمل_وهيتيسباك": "css_html_js_minify.html_minifier.condense_html_whitespace",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_هتمل_مينيفي": "css_html_js_minify.html_minifier.html_minify",
    "كس_هتمل_جس_مينيفي_هتمل_مينيفير_ونكوت_هتمل_اتريبوتيس": "css_html_js_minify.html_minifier.unquote_html_attributes",
}

CSS_HTML_JS_MINIFY_CONSTS = {
    "كس_هتمل_جس_مينيفي_فاريابليس_CSS_PROPS_TEXT": "css_html_js_minify.variables.CSS_PROPS_TEXT",
    "كس_هتمل_جس_مينيفي_كس_مينيفير_CSS_PROPS_TEXT": "css_html_js_minify.css_minifier.CSS_PROPS_TEXT",
}

IMPORT_MODULES = ['css_html_js_minify', 'css_html_js_minify.css_minifier', 'css_html_js_minify.html_minifier', 'css_html_js_minify.js_minifier', 'css_html_js_minify.minify', 'css_html_js_minify.variables']
IMPORT_CHECK = r"(?<![\w.])(?:css_html_js_minify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CSS_HTML_JS_MINIFY_HELP = [
    "# css_html_js_minify - مكتبة css_html_js_minify للغة APL",
]

_CSS_HTML_JS_MINIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _css_html_js_minify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CSS_HTML_JS_MINIFY_CONSTS:
        return CSS_HTML_JS_MINIFY_CONSTS[word]
    if word in CSS_HTML_JS_MINIFY_FUNCS:
        return CSS_HTML_JS_MINIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CSS_HTML_JS_MINIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CSS_HTML_JS_MINIFY_TOKEN.sub(_css_html_js_minify_replace, text)
