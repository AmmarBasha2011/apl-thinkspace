"""مولّد تلقائياً — مكتبة thinkspace لـ APL.

مكتبة thinkspace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية thinkspace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THINKSPACE_FUNCS = {
    "ثينكسباك_ستوراج_أدرج_نوت": "thinkspace.storage.insert_note",
    "ثينكسباك_ستوراج_احذف_نوت": "thinkspace.storage.delete_note",
    "ثينكسباك_ستوراج_تكرار_ريسينت": "thinkspace.storage.iter_recent",
    "ثينكسباك_ستوراج_توب_تاجس": "thinkspace.storage.top_tags",
    "ثينكسباك_ستوراج_جلب_نوت": "thinkspace.storage.get_note",
    "ثينكسباك_ستوراج_دب_مسار": "thinkspace.storage.db_path",
    "ثينكسباك_ستوراج_سيرتش_نوتيس": "thinkspace.storage.search_notes",
    "ثينكسباك_ستوراج_كونيكت": "thinkspace.storage.connect",
    "ثينكسباك_ستوراج_نو_يسو": "thinkspace.storage.now_iso",
    "ثينكسباك_ستوراج_نوت": "thinkspace.storage.Note",
    "ثينكسباك_ستوراج_يملك_فتس_5": "thinkspace.storage.has_fts5",
    "ثينكسباك_كلي_احذف": "thinkspace.cli.delete",
    "ثينكسباك_كلي_تاجس": "thinkspace.cli.tags",
    "ثينكسباك_كلي_دب_مسار_كمد": "thinkspace.cli.db_path_cmd",
    "ثينكسباك_كلي_سيرتش": "thinkspace.cli.search",
    "ثينكسباك_كلي_قائمة_نوتيس": "thinkspace.cli.list_notes",
    "ثينكسباك_كلي_مين": "thinkspace.cli.main",
    "ثينكسباك_كلي_نوت": "thinkspace.cli.note",
    "ثينكسباك_كلي_يكسبورت": "thinkspace.cli.export",
    "ثينكسباك_كونتيكست_ديتيكت_بروجيكت": "thinkspace.context.detect_project",
}

THINKSPACE_CONSTS = {
    "ثينكسباك_ستوراج_APP_NAME": "thinkspace.storage.APP_NAME",
    "ثينكسباك_ستوراج_APP_اوثور": "thinkspace.storage.APP_AUTHOR",
}

IMPORT_MODULES = ['thinkspace', 'thinkspace.cli', 'thinkspace.context', 'thinkspace.storage']
IMPORT_CHECK = r"(?<![\w.])(?:thinkspace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THINKSPACE_HELP = [
    "# thinkspace - مكتبة thinkspace للغة APL",
]

_THINKSPACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _thinkspace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THINKSPACE_CONSTS:
        return THINKSPACE_CONSTS[word]
    if word in THINKSPACE_FUNCS:
        return THINKSPACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THINKSPACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THINKSPACE_TOKEN.sub(_thinkspace_replace, text)
