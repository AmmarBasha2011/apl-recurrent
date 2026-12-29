Last updated: 2026-12-05

# مكتبة recurrent للغة APL

مكتبة recurrent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `recurrent`.

## التثبيت

```
عمار مكتبة تحميل recurrent
```

أو من داخل مشروعك:

```apl
استورد recurrent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `recurrent`، فلازم تكون متسطبة:

```
pip install recurrent
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 22، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكورينت_بارس` | `recurrent.parse` | دالة |
| `ريكورينت_كونستانتس_جلب_ترتيبي_فهرس` | `recurrent.constants.get_ordinal_index` | دالة |
| `ريكورينت_كونستانتس_جلب_دو_W` | `recurrent.constants.get_DoW` | دالة |
| `ريكورينت_كونستانتس_جلب_رقم` | `recurrent.constants.get_number` | دالة |
| `ريكورينت_كونستانتس_جلب_مو_Y` | `recurrent.constants.get_MoY` | دالة |
| `ريكورينت_كونستانتس_جلب_ونيت_فريق` | `recurrent.constants.get_unit_freq` | دالة |
| `ريكورينت_يفينت_بارسير_توكين` | `recurrent.event_parser.Token` | دالة |
| `ريكورينت_يفينت_بارسير_توكينيزير` | `recurrent.event_parser.Tokenizer` | دالة |
| `ريكورينت_يفينت_بارسير_توكينيزير_أنواع_ضبط` | `recurrent.event_parser.Tokenizer.types_set` | دالة |
| `ريكورينت_يفينت_بارسير_توكينيزير_لارجيست_كونتيجواوس_سوبسترينج` | `recurrent.event_parser.Tokenizer.largest_contiguous_substring` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت` | `recurrent.event_parser.RecurringEvent` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس` | `recurrent.event_parser.RecurringEvent.parse` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_بدء_اند_نهاية` | `recurrent.event_parser.RecurringEvent.parse_start_and_end` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_تاريخ` | `recurrent.event_parser.RecurringEvent.parse_date` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_وقت` | `recurrent.event_parser.RecurringEvent.parse_time` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_بارس_يفينت` | `recurrent.event_parser.RecurringEvent.parse_event` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_RFC_رول` | `recurrent.event_parser.RecurringEvent.get_RFC_rrule` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_بارامس` | `recurrent.event_parser.RecurringEvent.get_params` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_جلب_ساعة` | `recurrent.event_parser.RecurringEvent.get_hour` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_يت_تيميس` | `recurrent.event_parser.RecurringEvent.eat_times` | دالة |
| `ريكورينت_يفينت_بارسير_ريكورينج_يفينت_يكستراكت_يندينج` | `recurrent.event_parser.RecurringEvent.extract_ending` | دالة |
| `ريكورينت_يفينت_بارسير_نورماليز` | `recurrent.event_parser.normalize` | دالة |
| `ريكورينت_يفينت_بارسير_DEBUG` | `recurrent.event_parser.DEBUG` | ثابت |
| `ريكورينت_يفينت_بارسير_RE_END` | `recurrent.event_parser.RE_END` | ثابت |
| `ريكورينت_يفينت_بارسير_RE_EVENT` | `recurrent.event_parser.RE_EVENT` | ثابت |
| `ريكورينت_يفينت_بارسير_RE_START` | `recurrent.event_parser.RE_START` | ثابت |
