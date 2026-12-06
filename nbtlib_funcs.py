"""مولّد تلقائياً — مكتبة nbtlib لـ APL.

مكتبة nbtlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nbtlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NBTLIB_FUNCS = {
    "نبتليب_تاج_أساس": "nbtlib.tag.Base",
    "نبتليب_تاج_أساس_اكتب": "nbtlib.tag.Base.write",
    "نبتليب_تاج_أساس_بارس": "nbtlib.tag.Base.parse",
    "نبتليب_تاج_أساس_جلب_تاج": "nbtlib.tag.Base.get_tag",
    "نبتليب_تاج_أساس_سنبت": "nbtlib.tag.Base.snbt",
    "نبتليب_تاج_أساس_طابق": "nbtlib.tag.Base.match",
    "نبتليب_تاج_أساس_ونباك": "nbtlib.tag.Base.unpack",
    "نبتليب_تاج_اري": "nbtlib.tag.Array",
    "نبتليب_تاج_اري_اكتب": "nbtlib.tag.Array.write",
    "نبتليب_تاج_اري_بارس": "nbtlib.tag.Array.parse",
    "نبتليب_تاج_اري_ونباك": "nbtlib.tag.Array.unpack",
    "نبتليب_تاج_اقرأ_نص": "nbtlib.tag.read_string",
    "نبتليب_تاج_اقرأ_نوميريك": "nbtlib.tag.read_numeric",
    "نبتليب_تاج_اكتب_نص": "nbtlib.tag.write_string",
    "نبتليب_تاج_اكتب_نوميريك": "nbtlib.tag.write_numeric",
    "نبتليب_تاج_اوت_من_مدى": "nbtlib.tag.OutOfRange",
    "نبتليب_تاج_بيت": "nbtlib.tag.Byte",
    "نبتليب_تاج_بيت_اري": "nbtlib.tag.ByteArray",
    "نبتليب_تاج_جد_تاج": "nbtlib.tag.find_tag",
    "نبتليب_تاج_جلب_فورمات": "nbtlib.tag.get_format",
    "نبتليب_تاج_داوبل": "nbtlib.tag.Double",
    "نبتليب_تاج_داوبل_ونباك": "nbtlib.tag.Double.unpack",
    "نبتليب_تاج_شورت": "nbtlib.tag.Short",
    "نبتليب_تاج_صحيح": "nbtlib.tag.Int",
    "نبتليب_تاج_صحيح_اري": "nbtlib.tag.IntArray",
    "نبتليب_تاج_عشري": "nbtlib.tag.Float",
    "نبتليب_تاج_عشري_ونباك": "nbtlib.tag.Float.unpack",
    "نبتليب_تاج_قائمة": "nbtlib.tag.List",
    "نبتليب_تاج_قائمة_أدرج": "nbtlib.tag.List.insert",
    "نبتليب_تاج_قائمة_ألحق": "nbtlib.tag.List.append",
    "نبتليب_تاج_قائمة_اكتب": "nbtlib.tag.List.write",
    "نبتليب_تاج_قائمة_بارس": "nbtlib.tag.List.parse",
    "نبتليب_تاج_قائمة_جد": "nbtlib.tag.List.find",
    "نبتليب_تاج_قائمة_جلب": "nbtlib.tag.List.get",
    "نبتليب_تاج_قائمة_جلب_كل": "nbtlib.tag.List.get_all",
    "نبتليب_تاج_قائمة_طابق": "nbtlib.tag.List.match",
    "نبتليب_تاج_قائمة_كاست_عنصر": "nbtlib.tag.List.cast_item",
    "نبتليب_تاج_قائمة_مدّد": "nbtlib.tag.List.extend",
    "نبتليب_تاج_قائمة_ونباك": "nbtlib.tag.List.unpack",
    "نبتليب_تاج_قائمة_ينفير_قائمة_سوبتيب": "nbtlib.tag.List.infer_list_subtype",
    "نبتليب_تاج_كاست_خطأ": "nbtlib.tag.CastError",
    "نبتليب_تاج_كومباوند": "nbtlib.tag.Compound",
    "نبتليب_تاج_كومباوند_اكتب": "nbtlib.tag.Compound.write",
    "نبتليب_تاج_كومباوند_بارس": "nbtlib.tag.Compound.parse",
    "نبتليب_تاج_كومباوند_جد": "nbtlib.tag.Compound.find",
    "نبتليب_تاج_كومباوند_جلب": "nbtlib.tag.Compound.get",
    "نبتليب_تاج_كومباوند_جلب_كل": "nbtlib.tag.Compound.get_all",
    "نبتليب_تاج_كومباوند_طابق": "nbtlib.tag.Compound.match",
    "نبتليب_تاج_كومباوند_ميرج": "nbtlib.tag.Compound.merge",
    "نبتليب_تاج_كومباوند_ونباك": "nbtlib.tag.Compound.unpack",
    "نبتليب_تاج_كومباوند_ويث_ديفاولتس": "nbtlib.tag.Compound.with_defaults",
    "نبتليب_تاج_لونج": "nbtlib.tag.Long",
    "نبتليب_تاج_لونج_اري": "nbtlib.tag.LongArray",
    "نبتليب_تاج_نص": "nbtlib.tag.String",
    "نبتليب_تاج_نص_اكتب": "nbtlib.tag.String.write",
    "نبتليب_تاج_نص_بارس": "nbtlib.tag.String.parse",
    "نبتليب_تاج_نص_ونباك": "nbtlib.tag.String.unpack",
    "نبتليب_تاج_نهاية": "nbtlib.tag.End",
    "نبتليب_تاج_نهاية_ينستانتياتيون": "nbtlib.tag.EndInstantiation",
    "نبتليب_تاج_نوميريك": "nbtlib.tag.Numeric",
    "نبتليب_تاج_نوميريك_اكتب": "nbtlib.tag.Numeric.write",
    "نبتليب_تاج_نوميريك_بارس": "nbtlib.tag.Numeric.parse",
    "نبتليب_تاج_نوميريك_ينتيجير": "nbtlib.tag.NumericInteger",
    "نبتليب_تاج_نوميريك_ينتيجير_فروم_ونسيجنيد": "nbtlib.tag.NumericInteger.from_unsigned",
    "نبتليب_تاج_نوميريك_ينتيجير_ونباك": "nbtlib.tag.NumericInteger.unpack",
    "نبتليب_تاج_ينكومباتيبل_عنصر_نوع": "nbtlib.tag.IncompatibleItemType",
    "نبتليب_كلي_اقرأ": "nbtlib.cli.read",
    "نبتليب_كلي_اكتب": "nbtlib.cli.write",
    "نبتليب_كلي_ديسبلي": "nbtlib.cli.display",
    "نبتليب_كلي_ميرج": "nbtlib.cli.merge",
    "نبتليب_كلي_مين": "nbtlib.cli.main",
    "نبتليب_كلي_نبت_بيانات": "nbtlib.cli.nbt_data",
    "نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف": "nbtlib.contrib.minecraft.structure.StructureFile",
    "نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف_بيانات": "nbtlib.contrib.minecraft.structure.StructureFileData",
    "نبتليب_كونتريب_مينيكرافت_ستروكتور_ستروكتور_ملف_حمّل": "nbtlib.contrib.minecraft.structure.StructureFile.load",
    "نبتليب_ليتيرال_بارسير_بارس_نبت": "nbtlib.literal.parser.parse_nbt",
    "نبتليب_ليتيرال_بارسير_بارسير": "nbtlib.literal.parser.Parser",
    "نبتليب_ليتيرال_بارسير_بارسير_اري_عناصر": "nbtlib.literal.parser.Parser.array_items",
    "نبتليب_ليتيرال_بارسير_بارسير_التالي": "nbtlib.literal.parser.Parser.next",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس": "nbtlib.literal.parser.Parser.parse",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_بيت_اري": "nbtlib.literal.parser.Parser.parse_byte_array",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_رقم": "nbtlib.literal.parser.Parser.parse_number",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_صحيح_اري": "nbtlib.literal.parser.Parser.parse_int_array",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_قائمة": "nbtlib.literal.parser.Parser.parse_list",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_كوتيد_نص": "nbtlib.literal.parser.Parser.parse_quoted_string",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_كومباوند": "nbtlib.literal.parser.Parser.parse_compound",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_لونج_اري": "nbtlib.literal.parser.Parser.parse_long_array",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_نص": "nbtlib.literal.parser.Parser.parse_string",
    "نبتليب_ليتيرال_بارسير_بارسير_بارس_ينفاليد": "nbtlib.literal.parser.Parser.parse_invalid",
    "نبتليب_ليتيرال_بارسير_بارسير_خطأ": "nbtlib.literal.parser.Parser.error",
    "نبتليب_ليتيرال_بارسير_بارسير_كوليكت_توكينس_ونتيل": "nbtlib.literal.parser.Parser.collect_tokens_until",
    "نبتليب_ليتيرال_بارسير_بارسير_ونكوت_نص": "nbtlib.literal.parser.Parser.unquote_string",
    "نبتليب_ليتيرال_بارسير_توكين": "nbtlib.literal.parser.Token",
    "نبتليب_ليتيرال_بارسير_توكينيز": "nbtlib.literal.parser.tokenize",
    "نبتليب_ليتيرال_بارسير_ينفاليد_ليتيرال": "nbtlib.literal.parser.InvalidLiteral",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليز_تاج": "nbtlib.literal.serializer.serialize_tag",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير": "nbtlib.literal.serializer.Serializer",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_ديبث": "nbtlib.literal.serializer.Serializer.depth",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سترينجيفي_كومباوند_مفتاح": "nbtlib.literal.serializer.Serializer.stringify_compound_key",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز": "nbtlib.literal.serializer.Serializer.serialize",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_اري": "nbtlib.literal.serializer.Serializer.serialize_array",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_قائمة": "nbtlib.literal.serializer.Serializer.serialize_list",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_كومباوند": "nbtlib.literal.serializer.Serializer.serialize_compound",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_نص": "nbtlib.literal.serializer.Serializer.serialize_string",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_سيرياليز_نوميريك": "nbtlib.literal.serializer.Serializer.serialize_numeric",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_شاولد_يكسباند": "nbtlib.literal.serializer.Serializer.should_expand",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_يسكاب_نص": "nbtlib.literal.serializer.Serializer.escape_string",
    "نبتليب_ليتيرال_سيرياليزير_سيرياليزير_يكسباند": "nbtlib.literal.serializer.Serializer.expand",
    "نبتليب_مسار_بارس_اكسيسورس": "nbtlib.path.parse_accessors",
    "نبتليب_مسار_قائمة_فهرس": "nbtlib.path.ListIndex",
    "نبتليب_مسار_قائمة_فهرس_احذف": "nbtlib.path.ListIndex.delete",
    "نبتليب_مسار_قائمة_فهرس_جلب": "nbtlib.path.ListIndex.get",
    "نبتليب_مسار_قائمة_فهرس_ضبط": "nbtlib.path.ListIndex.set",
    "نبتليب_مسار_كان_بي_كونفيرتيد_إلى_صحيح": "nbtlib.path.can_be_converted_to_int",
    "نبتليب_مسار_كومباوند_طابق": "nbtlib.path.CompoundMatch",
    "نبتليب_مسار_كومباوند_طابق_جلب": "nbtlib.path.CompoundMatch.get",
    "نبتليب_مسار_مدّد_اكسيسورس": "nbtlib.path.extend_accessors",
    "نبتليب_مسار_مسار": "nbtlib.path.Path",
    "نبتليب_مسار_مسار_احذف": "nbtlib.path.Path.delete",
    "نبتليب_مسار_مسار_ترافيرس": "nbtlib.path.Path.traverse",
    "نبتليب_مسار_مسار_جلب": "nbtlib.path.Path.get",
    "نبتليب_مسار_مسار_ضبط": "nbtlib.path.Path.set",
    "نبتليب_مسار_مسار_فروم_اكسيسورس": "nbtlib.path.Path.from_accessors",
    "نبتليب_مسار_ناميد_مفتاح": "nbtlib.path.NamedKey",
    "نبتليب_مسار_ناميد_مفتاح_احذف": "nbtlib.path.NamedKey.delete",
    "نبتليب_مسار_ناميد_مفتاح_جلب": "nbtlib.path.NamedKey.get",
    "نبتليب_مسار_ناميد_مفتاح_ضبط": "nbtlib.path.NamedKey.set",
    "نبتليب_مسار_ينفاليد_مسار": "nbtlib.path.InvalidPath",
    "نبتليب_نبت_حمّل": "nbtlib.nbt.load",
    "نبتليب_نبت_ملف": "nbtlib.nbt.File",
    "نبتليب_نبت_ملف_اكتب": "nbtlib.nbt.File.write",
    "نبتليب_نبت_ملف_بارس": "nbtlib.nbt.File.parse",
    "نبتليب_نبت_ملف_حمّل": "nbtlib.nbt.File.load",
    "نبتليب_نبت_ملف_ساف": "nbtlib.nbt.File.save",
    "نبتليب_نبت_ملف_فروم_فيليوبج": "nbtlib.nbt.File.from_fileobj",
}

NBTLIB_CONSTS = {
}

IMPORT_MODULES = ['nbtlib', 'nbtlib.cli', 'nbtlib.contrib.minecraft.structure', 'nbtlib.literal.parser', 'nbtlib.literal.serializer', 'nbtlib.nbt', 'nbtlib.path', 'nbtlib.schema', 'nbtlib.tag']
IMPORT_CHECK = r"(?<![\w.])(?:nbtlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NBTLIB_HELP = [
    "# nbtlib - مكتبة nbtlib للغة APL",
]

_NBTLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nbtlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NBTLIB_CONSTS:
        return NBTLIB_CONSTS[word]
    if word in NBTLIB_FUNCS:
        return NBTLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NBTLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NBTLIB_TOKEN.sub(_nbtlib_replace, text)
