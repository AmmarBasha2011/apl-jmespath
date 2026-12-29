Last updated: 2026-12-01

# مكتبة jmespath للغة APL

استعلام JSON. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jmespath`.

## التثبيت

```
عمار مكتبة تحميل jmespath
```

أو من داخل مشروعك:

```apl
استورد jmespath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jmespath`، فلازم تكون متسطبة:

```
pip install jmespath
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 78، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيمس_باث_است_اند_يكسبريسيون` | `jmespath.ast.and_expression` | دالة |
| `جيمس_باث_است_بروجيكتيون` | `jmespath.ast.projection` | دالة |
| `جيمس_باث_است_بيب` | `jmespath.ast.pipe` | دالة |
| `جيمس_باث_است_سطّح` | `jmespath.ast.flatten` | دالة |
| `جيمس_باث_است_سوبيكسبريسيون` | `jmespath.ast.subexpression` | دالة |
| `جيمس_باث_است_شريحة` | `jmespath.ast.slice` | دالة |
| `جيمس_باث_است_صفّي_بروجيكتيون` | `jmespath.ast.filter_projection` | دالة |
| `جيمس_باث_است_فهرس` | `jmespath.ast.index` | دالة |
| `جيمس_باث_است_فهرس_يكسبريسيون` | `jmespath.ast.index_expression` | دالة |
| `جيمس_باث_است_فونكتيون_يكسبريسيون` | `jmespath.ast.function_expression` | دالة |
| `جيمس_باث_است_فيلد` | `jmespath.ast.field` | دالة |
| `جيمس_باث_است_قيمة_بروجيكتيون` | `jmespath.ast.value_projection` | دالة |
| `جيمس_باث_است_كورينت_نود` | `jmespath.ast.current_node` | دالة |
| `جيمس_باث_است_كومباراتور` | `jmespath.ast.comparator` | دالة |
| `جيمس_باث_است_ليتيرال` | `jmespath.ast.literal` | دالة |
| `جيمس_باث_است_مفتاح_فال_زوج` | `jmespath.ast.key_val_pair` | دالة |
| `جيمس_باث_است_مولتي_سيليكت_قائمة` | `jmespath.ast.multi_select_list` | دالة |
| `جيمس_باث_است_مولتي_سيليكت_قاموس` | `jmespath.ast.multi_select_dict` | دالة |
| `جيمس_باث_است_نوت_يكسبريسيون` | `jmespath.ast.not_expression` | دالة |
| `جيمس_باث_است_ور_يكسبريسيون` | `jmespath.ast.or_expression` | دالة |
| `جيمس_باث_است_يدينتيتي` | `jmespath.ast.identity` | دالة |
| `جيمس_باث_است_يكسبريف` | `jmespath.ast.expref` | دالة |
| `جيمس_باث_بارسير_بارسيد_نتيجة` | `jmespath.parser.ParsedResult` | دالة |
| `جيمس_باث_بارسير_بارسيد_نتيجة_سيرتش` | `jmespath.parser.ParsedResult.search` | دالة |
| `جيمس_باث_بارسير_بارسير` | `jmespath.parser.Parser` | دالة |
| `جيمس_باث_بارسير_بارسير_بارس` | `jmespath.parser.Parser.parse` | دالة |
| `جيمس_باث_بارسير_بارسير_بورج` | `jmespath.parser.Parser.purge` | دالة |
| `جيمس_باث_سيرتش` | `jmespath.search` | دالة |
| `جيمس_باث_فونكتيونس_سيجناتور` | `jmespath.functions.signature` | دالة |
| `جيمس_باث_فونكتيونس_فونكتيون_ريجيستري` | `jmespath.functions.FunctionRegistry` | دالة |
| `جيمس_باث_فونكتيونس_فونكتيونس` | `jmespath.functions.Functions` | دالة |
| `جيمس_باث_فونكتيونس_فونكتيونس_استدعاء_فونكتيون` | `jmespath.functions.Functions.call_function` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير` | `jmespath.visitor.TreeInterpreter` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_افتراضي_فيسيت` | `jmespath.visitor.TreeInterpreter.default_visit` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_اند_يكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_and_expression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_بروجيكتيون` | `jmespath.visitor.TreeInterpreter.visit_projection` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_بيب` | `jmespath.visitor.TreeInterpreter.visit_pipe` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_سطّح` | `jmespath.visitor.TreeInterpreter.visit_flatten` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_سوبيكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_subexpression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_شريحة` | `jmespath.visitor.TreeInterpreter.visit_slice` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_صفّي_بروجيكتيون` | `jmespath.visitor.TreeInterpreter.visit_filter_projection` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فهرس` | `jmespath.visitor.TreeInterpreter.visit_index` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فهرس_يكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_index_expression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فونكتيون_يكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_function_expression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فيلد` | `jmespath.visitor.TreeInterpreter.visit_field` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_قيمة_بروجيكتيون` | `jmespath.visitor.TreeInterpreter.visit_value_projection` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_كورينت` | `jmespath.visitor.TreeInterpreter.visit_current` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_كومباراتور` | `jmespath.visitor.TreeInterpreter.visit_comparator` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_ليتيرال` | `jmespath.visitor.TreeInterpreter.visit_literal` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مفتاح_فال_زوج` | `jmespath.visitor.TreeInterpreter.visit_key_val_pair` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مولتي_سيليكت_قائمة` | `jmespath.visitor.TreeInterpreter.visit_multi_select_list` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مولتي_سيليكت_قاموس` | `jmespath.visitor.TreeInterpreter.visit_multi_select_dict` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_نوت_يكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_not_expression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_ور_يكسبريسيون` | `jmespath.visitor.TreeInterpreter.visit_or_expression` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_يدينتيتي` | `jmespath.visitor.TreeInterpreter.visit_identity` | دالة |
| `جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_يكسبريف` | `jmespath.visitor.TreeInterpreter.visit_expref` | دالة |
| `جيمس_باث_فيسيتور_جرافيز_فيسيتور` | `jmespath.visitor.GraphvizVisitor` | دالة |
| `جيمس_باث_فيسيتور_جرافيز_فيسيتور_فيسيت` | `jmespath.visitor.GraphvizVisitor.visit` | دالة |
| `جيمس_باث_فيسيتور_خيارات` | `jmespath.visitor.Options` | دالة |
| `جيمس_باث_فيسيتور_فيسيتور` | `jmespath.visitor.Visitor` | دالة |
| `جيمس_باث_فيسيتور_فيسيتور_افتراضي_فيسيت` | `jmespath.visitor.Visitor.default_visit` | دالة |
| `جيمس_باث_فيسيتور_فيسيتور_فيسيت` | `jmespath.visitor.Visitor.visit` | دالة |
| `جيمس_باث_كومبات_جلب_ميثودس` | `jmespath.compat.get_methods` | دالة |
| `جيمس_باث_كومبات_ويث_ريبر_ميثود` | `jmespath.compat.with_repr_method` | دالة |
| `جيمس_باث_كومبات_ويث_نص_ميثود` | `jmespath.compat.with_str_method` | دالة |
| `جيمس_باث_كومبيل` | `jmespath.compile` | دالة |
| `جيمس_باث_ليكسير_ليكسير` | `jmespath.lexer.Lexer` | دالة |
| `جيمس_باث_ليكسير_ليكسير_توكينيز` | `jmespath.lexer.Lexer.tokenize` | دالة |
| `جيمس_باث_يكسيبتيونس_JMES_مسار_خطأ` | `jmespath.exceptions.JMESPathError` | دالة |
| `جيمس_باث_يكسيبتيونس_JMES_مسار_نوع_خطأ` | `jmespath.exceptions.JMESPathTypeError` | دالة |
| `جيمس_باث_يكسيبتيونس_اريتي_خطأ` | `jmespath.exceptions.ArityError` | دالة |
| `جيمس_باث_يكسيبتيونس_بارس_خطأ` | `jmespath.exceptions.ParseError` | دالة |
| `جيمس_باث_يكسيبتيونس_فارياديكت_اريتي_خطأ` | `jmespath.exceptions.VariadictArityError` | دالة |
| `جيمس_باث_يكسيبتيونس_ليكسير_خطأ` | `jmespath.exceptions.LexerError` | دالة |
| `جيمس_باث_يكسيبتيونس_ونكنون_فونكتيون_خطأ` | `jmespath.exceptions.UnknownFunctionError` | دالة |
| `جيمس_باث_يكسيبتيونس_يمبتي_يكسبريسيون_خطأ` | `jmespath.exceptions.EmptyExpressionError` | دالة |
| `جيمس_باث_يكسيبتيونس_ينكومبليت_يكسبريسيون_خطأ` | `jmespath.exceptions.IncompleteExpressionError` | دالة |
| `جيمس_باث_يكسيبتيونس_ينكومبليت_يكسبريسيون_خطأ_ضبط_يكسبريسيون` | `jmespath.exceptions.IncompleteExpressionError.set_expression` | دالة |
