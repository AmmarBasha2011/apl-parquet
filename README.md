Last updated: 2026-12-05

# مكتبة parquet للغة APL

مكتبة parquet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `parquet`.

## التثبيت

```
عمار مكتبة تحميل parquet
```

أو من داخل مشروعك:

```apl
استورد parquet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `parquet`، فلازم تكون متسطبة:

```
pip install parquet
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 38، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باركويت_اقرأ_بيانات_باج` | `parquet.read_data_page` | دالة |
| `باركويت_اقرأ_فوتير` | `parquet.read_footer` | دالة |
| `باركويت_باركويت_فورمات_استثناء` | `parquet.ParquetFormatException` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت` | `parquet.thrift_filetransport.TFileTransport` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_أغلق` | `parquet.thrift_filetransport.TFileTransport.close` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_افتح` | `parquet.thrift_filetransport.TFileTransport.open` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_اقرأ` | `parquet.thrift_filetransport.TFileTransport.read` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_اكتب` | `parquet.thrift_filetransport.TFileTransport.write` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_فلوش` | `parquet.thrift_filetransport.TFileTransport.flush` | دالة |
| `باركويت_ثريفت_فيليترانسبورت_T_ملف_ترانسبورت_هل_افتح` | `parquet.thrift_filetransport.TFileTransport.is_open` | دالة |
| `باركويت_جسون_وريتير` | `parquet.JsonWriter` | دالة |
| `باركويت_جسون_وريتير_وريتيرو` | `parquet.JsonWriter.writerow` | دالة |
| `باركويت_ريدير` | `parquet.reader` | دالة |
| `باركويت_ستشيما_ستشيما_هيلبير` | `parquet.schema.SchemaHelper` | دالة |
| `باركويت_ستشيما_ستشيما_هيلبير_أقصى_ديفينيتيون_ليفيل` | `parquet.schema.SchemaHelper.max_definition_level` | دالة |
| `باركويت_ستشيما_ستشيما_هيلبير_أقصى_ريبيتيتيون_ليفيل` | `parquet.schema.SchemaHelper.max_repetition_level` | دالة |
| `باركويت_ستشيما_ستشيما_هيلبير_ستشيما_يليمينت` | `parquet.schema.SchemaHelper.schema_element` | دالة |
| `باركويت_ستشيما_ستشيما_هيلبير_هل_ريكويريد` | `parquet.schema.SchemaHelper.is_required` | دالة |
| `باركويت_فرّغ` | `parquet.dump` | دالة |
| `باركويت_فرّغ_ميتاداتا` | `parquet.dump_metadata` | دالة |
| `باركويت_قاموس_ريدير` | `parquet.DictReader` | دالة |
| `باركويت_كونفيرتيد_أنواع_كونفيرت_كولومن` | `parquet.converted_types.convert_column` | دالة |
| `باركويت_كونفيرتيد_أنواع_ينتبيج` | `parquet.converted_types.intbig` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين` | `parquet.encoding.read_plain` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_بولين` | `parquet.encoding.read_plain_boolean` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_بيت_اري` | `parquet.encoding.read_plain_byte_array` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_بيت_اري_ثابت` | `parquet.encoding.read_plain_byte_array_fixed` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_داوبل` | `parquet.encoding.read_plain_double` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_صحيح_32` | `parquet.encoding.read_plain_int32` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_صحيح_64` | `parquet.encoding.read_plain_int64` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_صحيح_96` | `parquet.encoding.read_plain_int96` | دالة |
| `باركويت_ينكودينج_اقرأ_بلين_عشري` | `parquet.encoding.read_plain_float` | دالة |
| `باركويت_ينكودينج_اقرأ_بيتباكيد` | `parquet.encoding.read_bitpacked` | دالة |
| `باركويت_ينكودينج_اقرأ_بيتباكيد_ديبريكاتيد` | `parquet.encoding.read_bitpacked_deprecated` | دالة |
| `باركويت_ينكودينج_اقرأ_رل` | `parquet.encoding.read_rle` | دالة |
| `باركويت_ينكودينج_اقرأ_رل_بيت_باكيد_هيبريد` | `parquet.encoding.read_rle_bit_packed_hybrid` | دالة |
| `باركويت_ينكودينج_اقرأ_ونسيجنيد_فار_صحيح` | `parquet.encoding.read_unsigned_var_int` | دالة |
| `باركويت_ينكودينج_ويدث_فروم_أقصى_صحيح` | `parquet.encoding.width_from_max_int` | دالة |
| `باركويت_PY3` | `parquet.PY3` | ثابت |
| `باركويت_ثريفت_FILE` | `parquet.THRIFT_FILE` | ثابت |
| `باركويت_ستشيما_ثريفت_FILE` | `parquet.schema.THRIFT_FILE` | ثابت |
| `باركويت_كونفيرتيد_أنواع_DAYS_TO_ميليس` | `parquet.converted_types.DAYS_TO_MILLIS` | ثابت |
| `باركويت_كونفيرتيد_أنواع_PY3` | `parquet.converted_types.PY3` | ثابت |
| `باركويت_كونفيرتيد_أنواع_ثريفت_FILE` | `parquet.converted_types.THRIFT_FILE` | ثابت |
| `باركويت_ينكودينج_ARRAY_BYTE_STR` | `parquet.encoding.ARRAY_BYTE_STR` | ثابت |
| `باركويت_ينكودينج_PY3` | `parquet.encoding.PY3` | ثابت |
| `باركويت_ينكودينج_ثريفت_FILE` | `parquet.encoding.THRIFT_FILE` | ثابت |
