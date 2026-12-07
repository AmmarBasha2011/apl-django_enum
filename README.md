# مكتبة django_enum للغة APL

مكتبة django_enum للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_enum`.

## التثبيت

```
عمار مكتبة تحميل django_enum
```

أو من داخل مشروعك:

```apl
استورد django_enum
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_enum`، فلازم تكون متسطبة:

```
pip install django-enum
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 103، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين` | `django_enum.forms.ChoiceFieldMixin` | دالة |
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_إلى_بيثون` | `django_enum.forms.ChoiceFieldMixin.to_python` | دالة |
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_افتراضي_كويرك` | `django_enum.forms.ChoiceFieldMixin.default_coerce` | دالة |
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_بريبار_قيمة` | `django_enum.forms.ChoiceFieldMixin.prepare_value` | دالة |
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_فاليد_قيمة` | `django_enum.forms.ChoiceFieldMixin.valid_value` | دالة |
| `دجانجو_ينوم_فورمس_تشويك_فيلد_ميكسين_فاليدات` | `django_enum.forms.ChoiceFieldMixin.validate` | دالة |
| `دجانجو_ينوم_فورمس_علم_تشيكبوكس` | `django_enum.forms.FlagCheckbox` | دالة |
| `دجانجو_ينوم_فورمس_علم_سيليكت_مولتيبل` | `django_enum.forms.FlagSelectMultiple` | دالة |
| `دجانجو_ينوم_فورمس_علم_ميكسين` | `django_enum.forms.FlagMixin` | دالة |
| `دجانجو_ينوم_فورمس_علم_ميكسين_فورمات_قيمة` | `django_enum.forms.FlagMixin.format_value` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_راديو_سيليكت` | `django_enum.forms.NonStrictRadioSelect` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_سيليكت` | `django_enum.forms.NonStrictSelect` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_سيليكت_مولتيبل` | `django_enum.forms.NonStrictSelectMultiple` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_علم_تشيكبوكس` | `django_enum.forms.NonStrictFlagCheckbox` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_علم_سيليكت_مولتيبل` | `django_enum.forms.NonStrictFlagSelectMultiple` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_علم_ميكسين` | `django_enum.forms.NonStrictFlagMixin` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_علم_ميكسين_ريندير` | `django_enum.forms.NonStrictFlagMixin.render` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_ميكسين` | `django_enum.forms.NonStrictMixin` | دالة |
| `دجانجو_ينوم_فورمس_نون_صارم_ميكسين_ريندير` | `django_enum.forms.NonStrictMixin.render` | دالة |
| `دجانجو_ينوم_فورمس_ينوم_تشويك_فيلد` | `django_enum.forms.EnumChoiceField` | دالة |
| `دجانجو_ينوم_فورمس_ينوم_علم_فيلد` | `django_enum.forms.EnumFlagField` | دالة |
| `دجانجو_ينوم_فورمس_ينوم_علم_فيلد_يملك_تشانجيد` | `django_enum.forms.EnumFlagField.has_changed` | دالة |
| `دجانجو_ينوم_فورمس_ينوم_مولتيبل_تشويك_فيلد` | `django_enum.forms.EnumMultipleChoiceField` | دالة |
| `دجانجو_ينوم_فورمس_ينوم_مولتيبل_تشويك_فيلد_يملك_تشانجيد` | `django_enum.forms.EnumMultipleChoiceField.has_changed` | دالة |
| `دجانجو_ينوم_فيلدس_إلى_بيثون_ديفيريد_اتريبوت` | `django_enum.fields.ToPythonDeferredAttribute` | دالة |
| `دجانجو_ينوم_فيلدس_بيج_ينتيجير_علم_فيلد` | `django_enum.fields.BigIntegerFlagField` | دالة |
| `دجانجو_ينوم_فيلدس_سمال_ينتيجير_علم_فيلد` | `django_enum.fields.SmallIntegerFlagField` | دالة |
| `دجانجو_ينوم_فيلدس_صحيح_ينوم_فيلد` | `django_enum.fields.IntEnumField` | دالة |
| `دجانجو_ينوم_فيلدس_علم_فيلد` | `django_enum.fields.FlagField` | دالة |
| `دجانجو_ينوم_فيلدس_علم_فيلد_جلب_تشويسيس` | `django_enum.fields.FlagField.get_choices` | دالة |
| `دجانجو_ينوم_فيلدس_علم_فيلد_فورمفيلد` | `django_enum.fields.FlagField.formfield` | دالة |
| `دجانجو_ينوم_فيلدس_علم_فيلد_كونتريبوت_إلى_كلاس` | `django_enum.fields.FlagField.contribute_to_class` | دالة |
| `دجانجو_ينوم_فيلدس_يكسترا_بيج_ينتيجير_علم_فيلد` | `django_enum.fields.ExtraBigIntegerFlagField` | دالة |
| `دجانجو_ينوم_فيلدس_يكسترا_بيج_ينتيجير_علم_فيلد_كونتريبوت_إلى_كلاس` | `django_enum.fields.ExtraBigIntegerFlagField.contribute_to_class` | دالة |
| `دجانجو_ينوم_فيلدس_ينتيجير_علم_فيلد` | `django_enum.fields.IntegerFlagField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_بيج_ينتيجير_فيلد` | `django_enum.fields.EnumPositiveBigIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_سمال_ينتيجير_فيلد` | `django_enum.fields.EnumPositiveSmallIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_بوسيتيف_ينتيجير_فيلد` | `django_enum.fields.EnumPositiveIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_بيج_ينتيجير_فيلد` | `django_enum.fields.EnumBigIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد` | `django_enum.fields.EnumDateField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_إلى_بيثون` | `django_enum.fields.EnumDateField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumDateField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_فيلد_قيمة_إلى_نص` | `django_enum.fields.EnumDateField.value_to_string` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد` | `django_enum.fields.EnumDateTimeField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_إلى_بيثون` | `django_enum.fields.EnumDateTimeField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumDateTimeField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_تاريخ_وقت_فيلد_قيمة_إلى_نص` | `django_enum.fields.EnumDateTimeField.value_to_string` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_حرف_فيلد` | `django_enum.fields.EnumCharField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد` | `django_enum.fields.EnumDurationField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_إلى_بيثون` | `django_enum.fields.EnumDurationField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumDurationField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_دوراتيون_فيلد_قيمة_إلى_نص` | `django_enum.fields.EnumDurationField.value_to_string` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد` | `django_enum.fields.EnumDecimalField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_إلى_بيثون` | `django_enum.fields.EnumDecimalField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_بريب_قيمة` | `django_enum.fields.EnumDecimalField.get_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_دب_بريب_ساف` | `django_enum.fields.EnumDecimalField.get_db_prep_save` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumDecimalField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ديسيمال_فيلد_قيمة_إلى_نص` | `django_enum.fields.EnumDecimalField.value_to_string` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_سمال_ينتيجير_فيلد` | `django_enum.fields.EnumSmallIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_عشري_فيلد` | `django_enum.fields.EnumFloatField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فاليداتور_ادابتير` | `django_enum.fields.EnumValidatorAdapter` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فاليداتور_ادابتير_ديكونستروكت` | `django_enum.fields.EnumValidatorAdapter.deconstruct` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد` | `django_enum.fields.EnumField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_إلى_بيثون` | `django_enum.fields.EnumField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_افتراضي` | `django_enum.fields.EnumField.get_default` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_بريب_قيمة` | `django_enum.fields.EnumField.get_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_تشويسيس` | `django_enum.fields.EnumField.get_choices` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_ديكونستروكت` | `django_enum.fields.EnumField.deconstruct` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_فاكتوري` | `django_enum.fields.EnumFieldFactory` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_فاليدات` | `django_enum.fields.EnumField.validate` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_فروم_دب_قيمة` | `django_enum.fields.EnumField.from_db_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_فورمفيلد` | `django_enum.fields.EnumField.formfield` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_كونتريبوت_إلى_كلاس` | `django_enum.fields.EnumField.contribute_to_class` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_فيلد_كونسترينت_اسم` | `django_enum.fields.EnumField.constraint_name` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد` | `django_enum.fields.EnumTimeField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_إلى_بيثون` | `django_enum.fields.EnumTimeField.to_python` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumTimeField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_وقت_فيلد_قيمة_إلى_نص` | `django_enum.fields.EnumTimeField.value_to_string` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد` | `django_enum.fields.EnumExtraBigIntegerField` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_جلب_بريب_قيمة` | `django_enum.fields.EnumExtraBigIntegerField.get_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_جلب_دب_بريب_قيمة` | `django_enum.fields.EnumExtraBigIntegerField.get_db_prep_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_سيجنيد` | `django_enum.fields.EnumExtraBigIntegerField.signed` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_فروم_دب_قيمة` | `django_enum.fields.EnumExtraBigIntegerField.from_db_value` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_يكسترا_بيج_ينتيجير_فيلد_كونتريبوت_إلى_كلاس` | `django_enum.fields.EnumExtraBigIntegerField.contribute_to_class` | دالة |
| `دجانجو_ينوم_فيلدس_ينوم_ينتيجير_فيلد` | `django_enum.fields.EnumIntegerField` | دالة |
| `دجانجو_ينوم_كويري_يملك_أي_أعلام_لوكوب` | `django_enum.query.HasAnyFlagsLookup` | دالة |
| `دجانجو_ينوم_كويري_يملك_أي_أعلام_لوكوب_اس_سقل` | `django_enum.query.HasAnyFlagsLookup.as_sql` | دالة |
| `دجانجو_ينوم_كويري_يملك_كل_أعلام_لوكوب` | `django_enum.query.HasAllFlagsLookup` | دالة |
| `دجانجو_ينوم_كويري_يملك_كل_أعلام_لوكوب_اس_سقل` | `django_enum.query.HasAllFlagsLookup.as_sql` | دالة |
| `دجانجو_ينوم_وتيلس_تشويسيس` | `django_enum.utils.choices` | دالة |
| `دجانجو_ينوم_وتيلس_جلب_ضبط_بيتس` | `django_enum.utils.get_set_bits` | دالة |
| `دجانجو_ينوم_وتيلس_جلب_ضبط_قيم` | `django_enum.utils.get_set_values` | دالة |
| `دجانجو_ينوم_وتيلس_ديتيرمين_بريميتيف` | `django_enum.utils.determine_primitive` | دالة |
| `دجانجو_ينوم_وتيلس_ديسيمال_بارامس` | `django_enum.utils.decimal_params` | دالة |
| `دجانجو_ينوم_وتيلس_ديكومبوس` | `django_enum.utils.decompose` | دالة |
| `دجانجو_ينوم_وتيلس_قيم` | `django_enum.utils.values` | دالة |
| `دجانجو_ينوم_وتيلس_لابيلس` | `django_enum.utils.labels` | دالة |
| `دجانجو_ينوم_وتيلس_ميمبيرس` | `django_enum.utils.members` | دالة |
| `دجانجو_ينوم_وتيلس_ناميس` | `django_enum.utils.names` | دالة |
| `دجانجو_ينوم_وتيلس_هل_بوير_من_تو` | `django_enum.utils.is_power_of_two` | دالة |
| `دجانجو_ينوم_وتيلس_ويث_تيبيهينت` | `django_enum.utils.with_typehint` | دالة |
| `دجانجو_ينوم_ورلس_ريجيستير_ينوم_كونفيرتير` | `django_enum.urls.register_enum_converter` | دالة |
| `دجانجو_ينوم_فيلدس_EJECT` | `django_enum.fields.EJECT` | ثابت |
| `دجانجو_ينوم_فيلدس_MAX_كونسترينت_NAME_طول` | `django_enum.fields.MAX_CONSTRAINT_NAME_LENGTH` | ثابت |
| `دجانجو_ينوم_فيلدس_صارم` | `django_enum.fields.STRICT` | ثابت |
| `دجانجو_ينوم_فيلدس_كونفورم` | `django_enum.fields.CONFORM` | ثابت |
| `دجانجو_ينوم_وتيلس_TYPE_تشيكينج` | `django_enum.utils.TYPE_CHECKING` | ثابت |
