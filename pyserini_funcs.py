"""مولّد تلقائياً — مكتبة pyserini لـ APL.

مكتبة pyserini — مكتبة pyserini للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyserini، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSERINI_FUNCS = {
    "بيسيريني_توكينيز_جسون_كوليكتيون_اكتب_إلى_ملف": "pyserini.tokenize_json_collection.write_to_file",
    "بيسيريني_توكينيز_جسون_كوليكتيون_مين": "pyserini.tokenize_json_collection.main",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_سيتوب_بيسيريني_سيسيون": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.setup_pyserini_session",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_شغّل": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.run",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_هاندل_ميساج": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.handle_message",
    "بيسيريني_مولتيثريدينج_ثريد_ساف_عدد": "pyserini.multithreading.ThreadSafeCount",
    "بيسيريني_مولتيثريدينج_ثريد_ساف_عدد_ينكريمينت": "pyserini.multithreading.ThreadSafeCount.increment",
    "بيسيريني_مولتيثريدينج_كاونتيرس": "pyserini.multithreading.Counters",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس": "pyserini.eval.evaluate_dpr_retrieval.Tokens",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_بوس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.pos",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_شريحة": "pyserini.eval.evaluate_dpr_retrieval.Tokens.slice",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_كلمات": "pyserini.eval.evaluate_dpr_retrieval.Tokens.words",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ليماس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.lemmas",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_نجرامس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.ngrams",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_وفسيتس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.offsets",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ونتوكينيز": "pyserini.eval.evaluate_dpr_retrieval.Tokens.untokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ينتيتي_جراوبس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.entity_groups",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ينتيتيس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.entities",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير_توكينيز": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير_شوتدون": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer.shutdown",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_ريجيكس_طابق": "pyserini.eval.evaluate_dpr_retrieval.regex_match",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_توكينيز": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_يفالوات_ريتريفال": "pyserini.eval.evaluate_dpr_retrieval.evaluate_retrieval",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_يملك_انسويرس": "pyserini.eval.evaluate_dpr_retrieval.has_answers",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_اقرأ_انوتاتيونس": "pyserini.eval.evaluate_qa_overlap_retrieval.read_annotations",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_اقرأ_جسونل": "pyserini.eval.evaluate_qa_overlap_retrieval.read_jsonl",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_بوس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.pos",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_شريحة": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.slice",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_كلمات": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.words",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ليماس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.lemmas",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_نجرامس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.ngrams",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_وفسيتس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.offsets",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ونتوكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.untokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ينتيتي_جراوبس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.entity_groups",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ينتيتيس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.entities",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير_توكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير_شوتدون": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer.shutdown",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_ريجيكس_طابق": "pyserini.eval.evaluate_qa_overlap_retrieval.regex_match",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_توكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_يفالوات_ريتريفال": "pyserini.eval.evaluate_qa_overlap_retrieval.evaluate_retrieval",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_يملك_انسويرس": "pyserini.eval.evaluate_qa_overlap_retrieval.has_answers",
}

PYSERINI_CONSTS = {
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_LEMMA": "pyserini.eval.evaluate_dpr_retrieval.Tokens.LEMMA",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_NER": "pyserini.eval.evaluate_dpr_retrieval.Tokens.NER",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_POS": "pyserini.eval.evaluate_dpr_retrieval.Tokens.POS",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_SPAN": "pyserini.eval.evaluate_dpr_retrieval.Tokens.SPAN",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_TEXT": "pyserini.eval.evaluate_dpr_retrieval.Tokens.TEXT",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_TEXT_WS": "pyserini.eval.evaluate_dpr_retrieval.Tokens.TEXT_WS",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_ALPHA_NUM": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.ALPHA_NUM",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_NON_WS": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.NON_WS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_LEMMA": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.LEMMA",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_NER": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.NER",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_POS": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.POS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_SPAN": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.SPAN",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_TEXT": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.TEXT",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_TEXT_WS": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.TEXT_WS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_ديرنام": "pyserini.eval.evaluate_qa_overlap_retrieval.DIRNAME",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_ALPHA_NUM": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.ALPHA_NUM",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_NON_WS": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.NON_WS",
}

IMPORT_MODULES = ['pyserini', 'pyserini.2cr.atomic', 'pyserini.2cr.beir', 'pyserini.2cr.bright', 'pyserini.2cr.ciral', 'pyserini.2cr.dse', 'pyserini.2cr.m_beir', 'pyserini.2cr.miracl', 'pyserini.2cr.mmeb', 'pyserini.2cr.mrtydi', 'pyserini.2cr.msmarco', 'pyserini.2cr.odqa', 'pyserini.eval.evaluate_dpr_retrieval', 'pyserini.eval.evaluate_qa_overlap_retrieval', 'pyserini.multithreading', 'pyserini.server.mcp.pyserini_bridge', 'pyserini.tokenize_json_collection']
IMPORT_CHECK = r"(?<![\w.])(?:pyserini)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSERINI_HELP = [
    "# pyserini - مكتبة pyserini — مكتبة pyserini للغة APL",
]

_PYSERINI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyserini_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSERINI_CONSTS:
        return PYSERINI_CONSTS[word]
    if word in PYSERINI_FUNCS:
        return PYSERINI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSERINI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSERINI_TOKEN.sub(_pyserini_replace, text)
