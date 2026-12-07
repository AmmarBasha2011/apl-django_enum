"""مولّد تلقائياً — مكتبة django_enum لـ APL.

مكتبة django_enum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_enum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ENUM_FUNCS = {
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين": "django_enum.forms.ChoiceFieldMixin",
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_إلى_بيثون": "django_enum.forms.ChoiceFieldMixin.to_python",
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_افتراضي_كويرك": "django_enum.forms.ChoiceFieldMixin.default_coerce",
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_بريبار_قيمة": "django_enum.forms.ChoiceFieldMixin.prepare_value",
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_فاليد_قيمة": "django_enum.forms.ChoiceFieldMixin.valid_value",
    "دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_فاليدات": "django_enum.forms.ChoiceFieldMixin.validate",
    "دجانجو_ينوم_فورمس_علم_تشيكبوكس": "django_enum.forms.FlagCheckbox",
    "دجانجو_ينوم_فورمس_علم_سيليكت_مولتيبل": "django_enum.forms.FlagSelectMultiple",
    "دجانجو_ينوم_فورمس_علم_ميكسين": "django_enum.forms.FlagMixin",
    "دجانجو_ينوم_فورمس_علم_ميكسين_فورمات_قيمة": "django_enum.forms.FlagMixin.format_value",
    "دجانجو_ينوم_فورمس_نون_صارم_راديو_سيليكت": "django_enum.forms.NonStrictRadioSelect",
    "دجانجو_ينوم_فورمس_نون_صارم_سيليكت": "django_enum.forms.NonStrictSelect",
    "دجانجو_ينوم_فورمس_نون_صارم_سيليكت_مولتيبل": "django_enum.forms.NonStrictSelectMultiple",
    "دجانجو_ينوم_فورمس_نون_صارم_علم_تشيكبوكس": "django_enum.forms.NonStrictFlagCheckbox",
    "دجانجو_ينوم_فورمس_نون_صارم_علم_سيليكت_مولتيبل": "django_enum.forms.NonStrictFlagSelectMultiple",
    "دجانجو_ينوم_فورمس_نون_صارم_علم_ميكسين": "django_enum.forms.NonStrictFlagMixin",
    "دجانجو_ينوم_فورمس_نون_صارم_علم_ميكسين_ريندير": "django_enum.forms.NonStrictFlagMixin.render",
    "دجانجو_ينوم_فورمس_نون_صارم_ميكسين": "django_enum.forms.NonStrictMixin",
    "دجانجو_ينوم_فورمس_نون_صارم_ميكسين_ريندير": "django_enum.forms.NonStrictMixin.render",
    "دجانجو_ينوم_فورمس_ينوم_تشويك_فيلد": "django_enum.forms.EnumChoiceField",
    "دجانجو_ينوم_فورمس_ينوم_علم_فيلد": "django_enum.forms.EnumFlagField",
    "دجانجو_ينوم_فورمس_ينوم_علم_فيلد_يملك_تشانجيد": "django_enum.forms.EnumFlagField.has_changed",
    "دجانجو_ينوم_فورمس_ينوم_مولتيبل_تشويك_فيلد": "django_enum.forms.EnumMultipleChoiceField",
    "دجانجو_ينوم_فورمس_ينوم_مولتيبل_تشويك_فيلد_يملك_تشانجيد": "django_enum.forms.EnumMultipleChoiceField.has_changed",
    "دجانجو_ينوم_فيلدس_إلى_بيثون_ديفيريد_اتريبوت": "django_enum.fields.ToPythonDeferredAttribute",
    "دجانجو_ينوم_فيلدس_بيج_ينتيجير_علم_فيلد": "django_enum.fields.BigIntegerFlagField",
    "دجانجو_ينوم_فيلدس_سمال_ينتيجير_علم_فيلد": "django_enum.fields.SmallIntegerFlagField",
    "دجانجو_ينوم_فيلدس_صحيح_ينوم_فيلد": "django_enum.fields.IntEnumField",
    "دجانجو_ينوم_فيلدس_علم_فيلد": "django_enum.fields.FlagField",
    "دجانجو_ينوم_فيلدس_علم_فيلد_جلب_تشويسيس": "django_enum.fields.FlagField.get_choices",
    "دجانجو_ينوم_فيلدس_علم_فيلد_فورمفيلد": "django_enum.fields.FlagField.formfield",
    "دجانجو_ينوم_فيلدس_علم_فيلد_كونتريبوت_إلى_كلاس": "django_enum.fields.FlagField.contribute_to_class",
    "دجانجو_ينوم_فيلدس_يكسترا_بيج_ينتيجير_علم_فيلد": "django_enum.fields.ExtraBigIntegerFlagField",
    "دجانجو_ينوم_فيلدس_يكسترا_بيج_ينتيجير_علم_فيلد_كونتريبوت_إلى_كلاس": "django_enum.fields.ExtraBigIntegerFlagField.contribute_to_class",
    "دجانجو_ينوم_فيلدس_ينتيجير_علم_فيلد": "django_enum.fields.IntegerFlagField",
    "دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_بيج_ينتيجير_فيلد": "django_enum.fields.EnumPositiveBigIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_سمال_ينتيجير_فيلد": "django_enum.fields.EnumPositiveSmallIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_ينتيجير_فيلد": "django_enum.fields.EnumPositiveIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_بيج_ينتيجير_فيلد": "django_enum.fields.EnumBigIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد": "django_enum.fields.EnumDateField",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_إلى_بيثون": "django_enum.fields.EnumDateField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumDateField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_قيمة_إلى_نص": "django_enum.fields.EnumDateField.value_to_string",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد": "django_enum.fields.EnumDateTimeField",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_إلى_بيثون": "django_enum.fields.EnumDateTimeField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumDateTimeField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_قيمة_إلى_نص": "django_enum.fields.EnumDateTimeField.value_to_string",
    "دجانجو_ينوم_فيلدس_ينوم_حرف_فيلد": "django_enum.fields.EnumCharField",
    "دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد": "django_enum.fields.EnumDurationField",
    "دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_إلى_بيثون": "django_enum.fields.EnumDurationField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumDurationField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_قيمة_إلى_نص": "django_enum.fields.EnumDurationField.value_to_string",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد": "django_enum.fields.EnumDecimalField",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_إلى_بيثون": "django_enum.fields.EnumDecimalField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_بريب_قيمة": "django_enum.fields.EnumDecimalField.get_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_دب_بريب_ساف": "django_enum.fields.EnumDecimalField.get_db_prep_save",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumDecimalField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_قيمة_إلى_نص": "django_enum.fields.EnumDecimalField.value_to_string",
    "دجانجو_ينوم_فيلدس_ينوم_سمال_ينتيجير_فيلد": "django_enum.fields.EnumSmallIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_عشري_فيلد": "django_enum.fields.EnumFloatField",
    "دجانجو_ينوم_فيلدس_ينوم_فاليداتور_ادابتير": "django_enum.fields.EnumValidatorAdapter",
    "دجانجو_ينوم_فيلدس_ينوم_فاليداتور_ادابتير_ديكونستروكت": "django_enum.fields.EnumValidatorAdapter.deconstruct",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد": "django_enum.fields.EnumField",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_إلى_بيثون": "django_enum.fields.EnumField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_افتراضي": "django_enum.fields.EnumField.get_default",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_بريب_قيمة": "django_enum.fields.EnumField.get_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_تشويسيس": "django_enum.fields.EnumField.get_choices",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_ديكونستروكت": "django_enum.fields.EnumField.deconstruct",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_فاكتوري": "django_enum.fields.EnumFieldFactory",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_فاليدات": "django_enum.fields.EnumField.validate",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_فروم_دب_قيمة": "django_enum.fields.EnumField.from_db_value",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_فورمفيلد": "django_enum.fields.EnumField.formfield",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_كونتريبوت_إلى_كلاس": "django_enum.fields.EnumField.contribute_to_class",
    "دجانجو_ينوم_فيلدس_ينوم_فيلد_كونسترينت_اسم": "django_enum.fields.EnumField.constraint_name",
    "دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد": "django_enum.fields.EnumTimeField",
    "دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_إلى_بيثون": "django_enum.fields.EnumTimeField.to_python",
    "دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumTimeField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_قيمة_إلى_نص": "django_enum.fields.EnumTimeField.value_to_string",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد": "django_enum.fields.EnumExtraBigIntegerField",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_جلب_بريب_قيمة": "django_enum.fields.EnumExtraBigIntegerField.get_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_جلب_دب_بريب_قيمة": "django_enum.fields.EnumExtraBigIntegerField.get_db_prep_value",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_سيجنيد": "django_enum.fields.EnumExtraBigIntegerField.signed",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_فروم_دب_قيمة": "django_enum.fields.EnumExtraBigIntegerField.from_db_value",
    "دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_كونتريبوت_إلى_كلاس": "django_enum.fields.EnumExtraBigIntegerField.contribute_to_class",
    "دجانجو_ينوم_فيلدس_ينوم_ينتيجير_فيلد": "django_enum.fields.EnumIntegerField",
    "دجانجو_ينوم_كويري_يملك_أي_أعلام_لوكوب": "django_enum.query.HasAnyFlagsLookup",
    "دجانجو_ينوم_كويري_يملك_أي_أعلام_لوكوب_اس_سقل": "django_enum.query.HasAnyFlagsLookup.as_sql",
    "دجانجو_ينوم_كويري_يملك_كل_أعلام_لوكوب": "django_enum.query.HasAllFlagsLookup",
    "دجانجو_ينوم_كويري_يملك_كل_أعلام_لوكوب_اس_سقل": "django_enum.query.HasAllFlagsLookup.as_sql",
    "دجانجو_ينوم_وتيلس_تشويسيس": "django_enum.utils.choices",
    "دجانجو_ينوم_وتيلس_جلب_ضبط_بيتس": "django_enum.utils.get_set_bits",
    "دجانجو_ينوم_وتيلس_جلب_ضبط_قيم": "django_enum.utils.get_set_values",
    "دجانجو_ينوم_وتيلس_ديتيرمين_بريميتيف": "django_enum.utils.determine_primitive",
    "دجانجو_ينوم_وتيلس_ديسيمال_بارامس": "django_enum.utils.decimal_params",
    "دجانجو_ينوم_وتيلس_ديكومبوس": "django_enum.utils.decompose",
    "دجانجو_ينوم_وتيلس_قيم": "django_enum.utils.values",
    "دجانجو_ينوم_وتيلس_لابيلس": "django_enum.utils.labels",
    "دجانجو_ينوم_وتيلس_ميمبيرس": "django_enum.utils.members",
    "دجانجو_ينوم_وتيلس_ناميس": "django_enum.utils.names",
    "دجانجو_ينوم_وتيلس_هل_بوير_من_تو": "django_enum.utils.is_power_of_two",
    "دجانجو_ينوم_وتيلس_ويث_تيبيهينت": "django_enum.utils.with_typehint",
    "دجانجو_ينوم_ورلس_ريجيستير_ينوم_كونفيرتير": "django_enum.urls.register_enum_converter",
}

DJANGO_ENUM_CONSTS = {
    "دجانجو_ينوم_فيلدس_EJECT": "django_enum.fields.EJECT",
    "دجانجو_ينوم_فيلدس_MAX_كونسترينت_NAME_طول": "django_enum.fields.MAX_CONSTRAINT_NAME_LENGTH",
    "دجانجو_ينوم_فيلدس_صارم": "django_enum.fields.STRICT",
    "دجانجو_ينوم_فيلدس_كونفورم": "django_enum.fields.CONFORM",
    "دجانجو_ينوم_وتيلس_TYPE_تشيكينج": "django_enum.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['django_enum', 'django_enum.fields', 'django_enum.forms', 'django_enum.query', 'django_enum.urls', 'django_enum.utils']
IMPORT_CHECK = r"(?<![\w.])(?:django_enum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ENUM_HELP = [
    "# django_enum - مكتبة django_enum للغة APL",
]

_DJANGO_ENUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_enum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ENUM_CONSTS:
        return DJANGO_ENUM_CONSTS[word]
    if word in DJANGO_ENUM_FUNCS:
        return DJANGO_ENUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ENUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ENUM_TOKEN.sub(_django_enum_replace, text)
