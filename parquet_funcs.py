"""مولّد تلقائياً — مكتبة parquet لـ APL.

مكتبة parquet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parquet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARQUET_FUNCS = {
    "باركويت_اقرأ_بيانات_باج": "parquet.read_data_page",
    "باركويت_اقرأ_فوتير": "parquet.read_footer",
    "باركويت_باركويت_فورمات_استثناء": "parquet.ParquetFormatException",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت": "parquet.thrift_filetransport.TFileTransport",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_أغلق": "parquet.thrift_filetransport.TFileTransport.close",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_افتح": "parquet.thrift_filetransport.TFileTransport.open",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_اقرأ": "parquet.thrift_filetransport.TFileTransport.read",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_اكتب": "parquet.thrift_filetransport.TFileTransport.write",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_فلوش": "parquet.thrift_filetransport.TFileTransport.flush",
    "باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_هل_افتح": "parquet.thrift_filetransport.TFileTransport.is_open",
    "باركويت_جسون_وريتير": "parquet.JsonWriter",
    "باركويت_جسون_وريتير_وريتيرو": "parquet.JsonWriter.writerow",
    "باركويت_ريدير": "parquet.reader",
    "باركويت_ستشيما_ستشيما_هيلبير": "parquet.schema.SchemaHelper",
    "باركويت_ستشيما_ستشيما_هيلبير_أقصى_ديفينيتيون_ليفيل": "parquet.schema.SchemaHelper.max_definition_level",
    "باركويت_ستشيما_ستشيما_هيلبير_أقصى_ريبيتيتيون_ليفيل": "parquet.schema.SchemaHelper.max_repetition_level",
    "باركويت_ستشيما_ستشيما_هيلبير_ستشيما_يليمينت": "parquet.schema.SchemaHelper.schema_element",
    "باركويت_ستشيما_ستشيما_هيلبير_هل_ريكويريد": "parquet.schema.SchemaHelper.is_required",
    "باركويت_فرّغ": "parquet.dump",
    "باركويت_فرّغ_ميتاداتا": "parquet.dump_metadata",
    "باركويت_قاموس_ريدير": "parquet.DictReader",
    "باركويت_كونفيرتيد_أنواع_كونفيرت_كولومن": "parquet.converted_types.convert_column",
    "باركويت_كونفيرتيد_أنواع_ينتبيج": "parquet.converted_types.intbig",
    "باركويت_ينكودينج_اقرأ_بلين": "parquet.encoding.read_plain",
    "باركويت_ينكودينج_اقرأ_بلين_بولين": "parquet.encoding.read_plain_boolean",
    "باركويت_ينكودينج_اقرأ_بلين_بيت_اري": "parquet.encoding.read_plain_byte_array",
    "باركويت_ينكودينج_اقرأ_بلين_بيت_اري_ثابت": "parquet.encoding.read_plain_byte_array_fixed",
    "باركويت_ينكودينج_اقرأ_بلين_داوبل": "parquet.encoding.read_plain_double",
    "باركويت_ينكودينج_اقرأ_بلين_صحيح_32": "parquet.encoding.read_plain_int32",
    "باركويت_ينكودينج_اقرأ_بلين_صحيح_64": "parquet.encoding.read_plain_int64",
    "باركويت_ينكودينج_اقرأ_بلين_صحيح_96": "parquet.encoding.read_plain_int96",
    "باركويت_ينكودينج_اقرأ_بلين_عشري": "parquet.encoding.read_plain_float",
    "باركويت_ينكودينج_اقرأ_بيتباكيد": "parquet.encoding.read_bitpacked",
    "باركويت_ينكودينج_اقرأ_بيتباكيد_ديبريكاتيد": "parquet.encoding.read_bitpacked_deprecated",
    "باركويت_ينكودينج_اقرأ_رل": "parquet.encoding.read_rle",
    "باركويت_ينكودينج_اقرأ_رل_بيت_باكيد_هيبريد": "parquet.encoding.read_rle_bit_packed_hybrid",
    "باركويت_ينكودينج_اقرأ_ونسيجنيد_فار_صحيح": "parquet.encoding.read_unsigned_var_int",
    "باركويت_ينكودينج_ويدث_فروم_أقصى_صحيح": "parquet.encoding.width_from_max_int",
}

PARQUET_CONSTS = {
    "باركويت_PY3": "parquet.PY3",
    "باركويت_ثريفت_FILE": "parquet.THRIFT_FILE",
    "باركويت_ستشيما_ثريفت_FILE": "parquet.schema.THRIFT_FILE",
    "باركويت_كونفيرتيد_أنواع_DAYS_TO_ميليس": "parquet.converted_types.DAYS_TO_MILLIS",
    "باركويت_كونفيرتيد_أنواع_PY3": "parquet.converted_types.PY3",
    "باركويت_كونفيرتيد_أنواع_ثريفت_FILE": "parquet.converted_types.THRIFT_FILE",
    "باركويت_ينكودينج_ARRAY_BYTE_STR": "parquet.encoding.ARRAY_BYTE_STR",
    "باركويت_ينكودينج_PY3": "parquet.encoding.PY3",
    "باركويت_ينكودينج_ثريفت_FILE": "parquet.encoding.THRIFT_FILE",
}

IMPORT_MODULES = ['parquet', 'parquet.converted_types', 'parquet.encoding', 'parquet.schema', 'parquet.thrift_filetransport']
IMPORT_CHECK = r"(?<![\w.])(?:parquet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARQUET_HELP = [
    "# parquet - مكتبة parquet للغة APL",
]

_PARQUET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parquet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARQUET_CONSTS:
        return PARQUET_CONSTS[word]
    if word in PARQUET_FUNCS:
        return PARQUET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARQUET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARQUET_TOKEN.sub(_parquet_replace, text)
