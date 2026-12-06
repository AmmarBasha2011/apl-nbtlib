# مكتبة nbtlib للغة APL

مكتبة nbtlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nbtlib`.

## التثبيت

```
عمار مكتبة تحميل nbtlib
```

أو من داخل مشروعك:

```apl
استورد nbtlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nbtlib`، فلازم تكون متسطبة:

```
pip install nbtlib
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 135، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نبتليب_تاج_أساس` | `nbtlib.tag.Base` | دالة |
| `نبتليب_تاج_أساس_اكتب` | `nbtlib.tag.Base.write` | دالة |
| `نبتليب_تاج_أساس_بارس` | `nbtlib.tag.Base.parse` | دالة |
| `نبتليب_تاج_أساس_جلب_تاج` | `nbtlib.tag.Base.get_tag` | دالة |
| `نبتليب_تاج_أساس_سنبت` | `nbtlib.tag.Base.snbt` | دالة |
| `نبتليب_تاج_أساس_طابق` | `nbtlib.tag.Base.match` | دالة |
| `نبتليب_تاج_أساس_ونباك` | `nbtlib.tag.Base.unpack` | دالة |
| `نبتليب_تاج_اري` | `nbtlib.tag.Array` | دالة |
| `نبتليب_تاج_اري_اكتب` | `nbtlib.tag.Array.write` | دالة |
| `نبتليب_تاج_اري_بارس` | `nbtlib.tag.Array.parse` | دالة |
| `نبتليب_تاج_اري_ونباك` | `nbtlib.tag.Array.unpack` | دالة |
| `نبتليب_تاج_اقرأ_نص` | `nbtlib.tag.read_string` | دالة |
| `نبتليب_تاج_اقرأ_نوميريك` | `nbtlib.tag.read_numeric` | دالة |
| `نبتليب_تاج_اكتب_نص` | `nbtlib.tag.write_string` | دالة |
| `نبتليب_تاج_اكتب_نوميريك` | `nbtlib.tag.write_numeric` | دالة |
| `نبتليب_تاج_اوت_من_مدى` | `nbtlib.tag.OutOfRange` | دالة |
| `نبتليب_تاج_بيت` | `nbtlib.tag.Byte` | دالة |
| `نبتليب_تاج_بيت_اري` | `nbtlib.tag.ByteArray` | دالة |
| `نبتليب_تاج_جد_تاج` | `nbtlib.tag.find_tag` | دالة |
| `نبتليب_تاج_جلب_فورمات` | `nbtlib.tag.get_format` | دالة |
| `نبتليب_تاج_داوبل` | `nbtlib.tag.Double` | دالة |
| `نبتليب_تاج_داوبل_ونباك` | `nbtlib.tag.Double.unpack` | دالة |
| `نبتليب_تاج_شورت` | `nbtlib.tag.Short` | دالة |
| `نبتليب_تاج_صحيح` | `nbtlib.tag.Int` | دالة |
| `نبتليب_تاج_صحيح_اري` | `nbtlib.tag.IntArray` | دالة |
| `نبتليب_تاج_عشري` | `nbtlib.tag.Float` | دالة |
| `نبتليب_تاج_عشري_ونباك` | `nbtlib.tag.Float.unpack` | دالة |
| `نبتليب_تاج_قائمة` | `nbtlib.tag.List` | دالة |
| `نبتليب_تاج_قائمة_أدرج` | `nbtlib.tag.List.insert` | دالة |
| `نبتليب_تاج_قائمة_ألحق` | `nbtlib.tag.List.append` | دالة |
| `نبتليب_تاج_قائمة_اكتب` | `nbtlib.tag.List.write` | دالة |
| `نبتليب_تاج_قائمة_بارس` | `nbtlib.tag.List.parse` | دالة |
| `نبتليب_تاج_قائمة_جد` | `nbtlib.tag.List.find` | دالة |
| `نبتليب_تاج_قائمة_جلب` | `nbtlib.tag.List.get` | دالة |
| `نبتليب_تاج_قائمة_جلب_كل` | `nbtlib.tag.List.get_all` | دالة |
| `نبتليب_تاج_قائمة_طابق` | `nbtlib.tag.List.match` | دالة |
| `نبتليب_تاج_قائمة_كاست_عنصر` | `nbtlib.tag.List.cast_item` | دالة |
| `نبتليب_تاج_قائمة_مدّد` | `nbtlib.tag.List.extend` | دالة |
| `نبتليب_تاج_قائمة_ونباك` | `nbtlib.tag.List.unpack` | دالة |
| `نبتليب_تاج_قائمة_ينفير_قائمة_سوبتيب` | `nbtlib.tag.List.infer_list_subtype` | دالة |
| `نبتليب_تاج_كاست_خطأ` | `nbtlib.tag.CastError` | دالة |
| `نبتليب_تاج_كومباوند` | `nbtlib.tag.Compound` | دالة |
| `نبتليب_تاج_كومباوند_اكتب` | `nbtlib.tag.Compound.write` | دالة |
| `نبتليب_تاج_كومباوند_بارس` | `nbtlib.tag.Compound.parse` | دالة |
| `نبتليب_تاج_كومباوند_جد` | `nbtlib.tag.Compound.find` | دالة |
| `نبتليب_تاج_كومباوند_جلب` | `nbtlib.tag.Compound.get` | دالة |
| `نبتليب_تاج_كومباوند_جلب_كل` | `nbtlib.tag.Compound.get_all` | دالة |
| `نبتليب_تاج_كومباوند_طابق` | `nbtlib.tag.Compound.match` | دالة |
| `نبتليب_تاج_كومباوند_ميرج` | `nbtlib.tag.Compound.merge` | دالة |
| `نبتليب_تاج_كومباوند_ونباك` | `nbtlib.tag.Compound.unpack` | دالة |
| `نبتليب_تاج_كومباوند_ويث_ديفاولتس` | `nbtlib.tag.Compound.with_defaults` | دالة |
| `نبتليب_تاج_لونج` | `nbtlib.tag.Long` | دالة |
| `نبتليب_تاج_لونج_اري` | `nbtlib.tag.LongArray` | دالة |
| `نبتليب_تاج_نص` | `nbtlib.tag.String` | دالة |
| `نبتليب_تاج_نص_اكتب` | `nbtlib.tag.String.write` | دالة |
| `نبتليب_تاج_نص_بارس` | `nbtlib.tag.String.parse` | دالة |
| `نبتليب_تاج_نص_ونباك` | `nbtlib.tag.String.unpack` | دالة |
| `نبتليب_تاج_نهاية` | `nbtlib.tag.End` | دالة |
| `نبتليب_تاج_نهاية_ينستانتياتيون` | `nbtlib.tag.EndInstantiation` | دالة |
| `نبتليب_تاج_نوميريك` | `nbtlib.tag.Numeric` | دالة |
| `نبتليب_تاج_نوميريك_اكتب` | `nbtlib.tag.Numeric.write` | دالة |
| `نبتليب_تاج_نوميريك_بارس` | `nbtlib.tag.Numeric.parse` | دالة |
| `نبتليب_تاج_نوميريك_ينتيجير` | `nbtlib.tag.NumericInteger` | دالة |
| `نبتليب_تاج_نوميريك_ينتيجير_فروم_ونسيجنيد` | `nbtlib.tag.NumericInteger.from_unsigned` | دالة |
| `نبتليب_تاج_نوميريك_ينتيجير_ونباك` | `nbtlib.tag.NumericInteger.unpack` | دالة |
| `نبتليب_تاج_ينكومباتيبل_عنصر_نوع` | `nbtlib.tag.IncompatibleItemType` | دالة |
| `نبتليب_كلي_اقرأ` | `nbtlib.cli.read` | دالة |
| `نبتليب_كلي_اكتب` | `nbtlib.cli.write` | دالة |
| `نبتليب_كلي_ديسبلي` | `nbtlib.cli.display` | دالة |
| `نبتليب_كلي_ميرج` | `nbtlib.cli.merge` | دالة |
| `نبتليب_كلي_مين` | `nbtlib.cli.main` | دالة |
| `نبتليب_كلي_نبت_بيانات` | `nbtlib.cli.nbt_data` | دالة |
| `نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف` | `nbtlib.contrib.minecraft.structure.StructureFile` | دالة |
| `نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف_بيانات` | `nbtlib.contrib.minecraft.structure.StructureFileData` | دالة |
| `نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف_حمّل` | `nbtlib.contrib.minecraft.structure.StructureFile.load` | دالة |
| `نبتليب_ليتيرال_بارسير_بارس_نبت` | `nbtlib.literal.parser.parse_nbt` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير` | `nbtlib.literal.parser.Parser` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_اري_عناصر` | `nbtlib.literal.parser.Parser.array_items` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_التالي` | `nbtlib.literal.parser.Parser.next` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس` | `nbtlib.literal.parser.Parser.parse` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_بيت_اري` | `nbtlib.literal.parser.Parser.parse_byte_array` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_رقم` | `nbtlib.literal.parser.Parser.parse_number` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_صحيح_اري` | `nbtlib.literal.parser.Parser.parse_int_array` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_قائمة` | `nbtlib.literal.parser.Parser.parse_list` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_كوتيد_نص` | `nbtlib.literal.parser.Parser.parse_quoted_string` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_كومباوند` | `nbtlib.literal.parser.Parser.parse_compound` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_لونج_اري` | `nbtlib.literal.parser.Parser.parse_long_array` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_نص` | `nbtlib.literal.parser.Parser.parse_string` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_بارس_ينفاليد` | `nbtlib.literal.parser.Parser.parse_invalid` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_خطأ` | `nbtlib.literal.parser.Parser.error` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_كوليكت_توكينس_ونتيل` | `nbtlib.literal.parser.Parser.collect_tokens_until` | دالة |
| `نبتليب_ليتيرال_بارسير_بارسير_ونكوت_نص` | `nbtlib.literal.parser.Parser.unquote_string` | دالة |
| `نبتليب_ليتيرال_بارسير_توكين` | `nbtlib.literal.parser.Token` | دالة |
| `نبتليب_ليتيرال_بارسير_توكينيز` | `nbtlib.literal.parser.tokenize` | دالة |
| `نبتليب_ليتيرال_بارسير_ينفاليد_ليتيرال` | `nbtlib.literal.parser.InvalidLiteral` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليز_تاج` | `nbtlib.literal.serializer.serialize_tag` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير` | `nbtlib.literal.serializer.Serializer` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_ديبث` | `nbtlib.literal.serializer.Serializer.depth` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سترينجيفي_كومباوند_مفتاح` | `nbtlib.literal.serializer.Serializer.stringify_compound_key` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز` | `nbtlib.literal.serializer.Serializer.serialize` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_اري` | `nbtlib.literal.serializer.Serializer.serialize_array` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_قائمة` | `nbtlib.literal.serializer.Serializer.serialize_list` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_كومباوند` | `nbtlib.literal.serializer.Serializer.serialize_compound` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_نص` | `nbtlib.literal.serializer.Serializer.serialize_string` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_نوميريك` | `nbtlib.literal.serializer.Serializer.serialize_numeric` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_شاولد_يكسباند` | `nbtlib.literal.serializer.Serializer.should_expand` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_يسكاب_نص` | `nbtlib.literal.serializer.Serializer.escape_string` | دالة |
| `نبتليب_ليتيرال_سيرياليزير_سيرياليزير_يكسباند` | `nbtlib.literal.serializer.Serializer.expand` | دالة |
| `نبتليب_مسار_بارس_اكسيسورس` | `nbtlib.path.parse_accessors` | دالة |
| `نبتليب_مسار_قائمة_فهرس` | `nbtlib.path.ListIndex` | دالة |
| `نبتليب_مسار_قائمة_فهرس_احذف` | `nbtlib.path.ListIndex.delete` | دالة |
| `نبتليب_مسار_قائمة_فهرس_جلب` | `nbtlib.path.ListIndex.get` | دالة |
| `نبتليب_مسار_قائمة_فهرس_ضبط` | `nbtlib.path.ListIndex.set` | دالة |
| `نبتليب_مسار_كان_بي_كونفيرتيد_إلى_صحيح` | `nbtlib.path.can_be_converted_to_int` | دالة |
| `نبتليب_مسار_كومباوند_طابق` | `nbtlib.path.CompoundMatch` | دالة |
| `نبتليب_مسار_كومباوند_طابق_جلب` | `nbtlib.path.CompoundMatch.get` | دالة |
| `نبتليب_مسار_مدّد_اكسيسورس` | `nbtlib.path.extend_accessors` | دالة |
| `نبتليب_مسار_مسار` | `nbtlib.path.Path` | دالة |
| `نبتليب_مسار_مسار_احذف` | `nbtlib.path.Path.delete` | دالة |
| `نبتليب_مسار_مسار_ترافيرس` | `nbtlib.path.Path.traverse` | دالة |
| `نبتليب_مسار_مسار_جلب` | `nbtlib.path.Path.get` | دالة |
| `نبتليب_مسار_مسار_ضبط` | `nbtlib.path.Path.set` | دالة |
| `نبتليب_مسار_مسار_فروم_اكسيسورس` | `nbtlib.path.Path.from_accessors` | دالة |
| `نبتليب_مسار_ناميد_مفتاح` | `nbtlib.path.NamedKey` | دالة |
| `نبتليب_مسار_ناميد_مفتاح_احذف` | `nbtlib.path.NamedKey.delete` | دالة |
| `نبتليب_مسار_ناميد_مفتاح_جلب` | `nbtlib.path.NamedKey.get` | دالة |
| `نبتليب_مسار_ناميد_مفتاح_ضبط` | `nbtlib.path.NamedKey.set` | دالة |
| `نبتليب_مسار_ينفاليد_مسار` | `nbtlib.path.InvalidPath` | دالة |
| `نبتليب_نبت_حمّل` | `nbtlib.nbt.load` | دالة |
| `نبتليب_نبت_ملف` | `nbtlib.nbt.File` | دالة |
| `نبتليب_نبت_ملف_اكتب` | `nbtlib.nbt.File.write` | دالة |
| `نبتليب_نبت_ملف_بارس` | `nbtlib.nbt.File.parse` | دالة |
| `نبتليب_نبت_ملف_حمّل` | `nbtlib.nbt.File.load` | دالة |
| `نبتليب_نبت_ملف_ساف` | `nbtlib.nbt.File.save` | دالة |
| `نبتليب_نبت_ملف_فروم_فيليوبج` | `nbtlib.nbt.File.from_fileobj` | دالة |
