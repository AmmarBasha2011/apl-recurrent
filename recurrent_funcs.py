"""مولّد تلقائياً — مكتبة recurrent لـ APL.

مكتبة recurrent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recurrent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECURRENT_FUNCS = {
    "ريكورينت_بارس": "recurrent.parse",
    "ريكورينت_كونستانتس_جلب_ترتيبي_فهرس": "recurrent.constants.get_ordinal_index",
    "ريكورينت_كونستانتس_جلب_دو_W": "recurrent.constants.get_DoW",
    "ريكورينت_كونستانتس_جلب_رقم": "recurrent.constants.get_number",
    "ريكورينت_كونستانتس_جلب_مو_Y": "recurrent.constants.get_MoY",
    "ريكورينت_كونستانتس_جلب_ونيت_فريق": "recurrent.constants.get_unit_freq",
    "ريكورينت_يفينت_بارسير_توكين": "recurrent.event_parser.Token",
    "ريكورينت_يفينت_بارسير_توكينيزير": "recurrent.event_parser.Tokenizer",
    "ريكورينت_يفينت_بارسير_توكينيزير_أنواع_ضبط": "recurrent.event_parser.Tokenizer.types_set",
    "ريكورينت_يفينت_بارسير_توكينيزير_لارجيست_كونتيجواوس_سوبسترينج": "recurrent.event_parser.Tokenizer.largest_contiguous_substring",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت": "recurrent.event_parser.RecurringEvent",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس": "recurrent.event_parser.RecurringEvent.parse",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_بدء_اند_نهاية": "recurrent.event_parser.RecurringEvent.parse_start_and_end",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_تاريخ": "recurrent.event_parser.RecurringEvent.parse_date",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_وقت": "recurrent.event_parser.RecurringEvent.parse_time",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_يفينت": "recurrent.event_parser.RecurringEvent.parse_event",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_RFC_رول": "recurrent.event_parser.RecurringEvent.get_RFC_rrule",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_بارامس": "recurrent.event_parser.RecurringEvent.get_params",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_ساعة": "recurrent.event_parser.RecurringEvent.get_hour",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_يت_تيميس": "recurrent.event_parser.RecurringEvent.eat_times",
    "ريكورينت_يفينت_بارسير_ريكورينج_يفينت_يكستراكت_يندينج": "recurrent.event_parser.RecurringEvent.extract_ending",
    "ريكورينت_يفينت_بارسير_نورماليز": "recurrent.event_parser.normalize",
}

RECURRENT_CONSTS = {
    "ريكورينت_يفينت_بارسير_DEBUG": "recurrent.event_parser.DEBUG",
    "ريكورينت_يفينت_بارسير_RE_END": "recurrent.event_parser.RE_END",
    "ريكورينت_يفينت_بارسير_RE_EVENT": "recurrent.event_parser.RE_EVENT",
    "ريكورينت_يفينت_بارسير_RE_START": "recurrent.event_parser.RE_START",
}

IMPORT_MODULES = ['recurrent', 'recurrent.constants', 'recurrent.event_parser']
IMPORT_CHECK = r"(?<![\w.])(?:recurrent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECURRENT_HELP = [
    "# recurrent - مكتبة recurrent للغة APL",
]

_RECURRENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recurrent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECURRENT_CONSTS:
        return RECURRENT_CONSTS[word]
    if word in RECURRENT_FUNCS:
        return RECURRENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECURRENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECURRENT_TOKEN.sub(_recurrent_replace, text)
