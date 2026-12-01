"""مولّد تلقائياً — مكتبة jmespath لـ APL.

استعلام JSON.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jmespath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JMESPATH_FUNCS = {
    "جيمس_باث_است_اند_يكسبريسيون": "jmespath.ast.and_expression",
    "جيمس_باث_است_بروجيكتيون": "jmespath.ast.projection",
    "جيمس_باث_است_بيب": "jmespath.ast.pipe",
    "جيمس_باث_است_سطّح": "jmespath.ast.flatten",
    "جيمس_باث_است_سوبيكسبريسيون": "jmespath.ast.subexpression",
    "جيمس_باث_است_شريحة": "jmespath.ast.slice",
    "جيمس_باث_است_صفّي_بروجيكتيون": "jmespath.ast.filter_projection",
    "جيمس_باث_است_فهرس": "jmespath.ast.index",
    "جيمس_باث_است_فهرس_يكسبريسيون": "jmespath.ast.index_expression",
    "جيمس_باث_است_فونكتيون_يكسبريسيون": "jmespath.ast.function_expression",
    "جيمس_باث_است_فيلد": "jmespath.ast.field",
    "جيمس_باث_است_قيمة_بروجيكتيون": "jmespath.ast.value_projection",
    "جيمس_باث_است_كورينت_نود": "jmespath.ast.current_node",
    "جيمس_باث_است_كومباراتور": "jmespath.ast.comparator",
    "جيمس_باث_است_ليتيرال": "jmespath.ast.literal",
    "جيمس_باث_است_مفتاح_فال_زوج": "jmespath.ast.key_val_pair",
    "جيمس_باث_است_مولتي_سيليكت_قائمة": "jmespath.ast.multi_select_list",
    "جيمس_باث_است_مولتي_سيليكت_قاموس": "jmespath.ast.multi_select_dict",
    "جيمس_باث_است_نوت_يكسبريسيون": "jmespath.ast.not_expression",
    "جيمس_باث_است_ور_يكسبريسيون": "jmespath.ast.or_expression",
    "جيمس_باث_است_يدينتيتي": "jmespath.ast.identity",
    "جيمس_باث_است_يكسبريف": "jmespath.ast.expref",
    "جيمس_باث_بارسير_بارسيد_نتيجة": "jmespath.parser.ParsedResult",
    "جيمس_باث_بارسير_بارسيد_نتيجة_سيرتش": "jmespath.parser.ParsedResult.search",
    "جيمس_باث_بارسير_بارسير": "jmespath.parser.Parser",
    "جيمس_باث_بارسير_بارسير_بارس": "jmespath.parser.Parser.parse",
    "جيمس_باث_بارسير_بارسير_بورج": "jmespath.parser.Parser.purge",
    "جيمس_باث_سيرتش": "jmespath.search",
    "جيمس_باث_فونكتيونس_سيجناتور": "jmespath.functions.signature",
    "جيمس_باث_فونكتيونس_فونكتيون_ريجيستري": "jmespath.functions.FunctionRegistry",
    "جيمس_باث_فونكتيونس_فونكتيونس": "jmespath.functions.Functions",
    "جيمس_باث_فونكتيونس_فونكتيونس_استدعاء_فونكتيون": "jmespath.functions.Functions.call_function",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير": "jmespath.visitor.TreeInterpreter",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_افتراضي_فيسيت": "jmespath.visitor.TreeInterpreter.default_visit",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_اند_يكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_and_expression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_بروجيكتيون": "jmespath.visitor.TreeInterpreter.visit_projection",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_بيب": "jmespath.visitor.TreeInterpreter.visit_pipe",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_سطّح": "jmespath.visitor.TreeInterpreter.visit_flatten",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_سوبيكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_subexpression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_شريحة": "jmespath.visitor.TreeInterpreter.visit_slice",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_صفّي_بروجيكتيون": "jmespath.visitor.TreeInterpreter.visit_filter_projection",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فهرس": "jmespath.visitor.TreeInterpreter.visit_index",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فهرس_يكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_index_expression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فونكتيون_يكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_function_expression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_فيلد": "jmespath.visitor.TreeInterpreter.visit_field",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_قيمة_بروجيكتيون": "jmespath.visitor.TreeInterpreter.visit_value_projection",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_كورينت": "jmespath.visitor.TreeInterpreter.visit_current",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_كومباراتور": "jmespath.visitor.TreeInterpreter.visit_comparator",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_ليتيرال": "jmespath.visitor.TreeInterpreter.visit_literal",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مفتاح_فال_زوج": "jmespath.visitor.TreeInterpreter.visit_key_val_pair",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مولتي_سيليكت_قائمة": "jmespath.visitor.TreeInterpreter.visit_multi_select_list",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_مولتي_سيليكت_قاموس": "jmespath.visitor.TreeInterpreter.visit_multi_select_dict",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_نوت_يكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_not_expression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_ور_يكسبريسيون": "jmespath.visitor.TreeInterpreter.visit_or_expression",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_يدينتيتي": "jmespath.visitor.TreeInterpreter.visit_identity",
    "جيمس_باث_فيسيتور_تري_ينتيربريتير_فيسيت_يكسبريف": "jmespath.visitor.TreeInterpreter.visit_expref",
    "جيمس_باث_فيسيتور_جرافيز_فيسيتور": "jmespath.visitor.GraphvizVisitor",
    "جيمس_باث_فيسيتور_جرافيز_فيسيتور_فيسيت": "jmespath.visitor.GraphvizVisitor.visit",
    "جيمس_باث_فيسيتور_خيارات": "jmespath.visitor.Options",
    "جيمس_باث_فيسيتور_فيسيتور": "jmespath.visitor.Visitor",
    "جيمس_باث_فيسيتور_فيسيتور_افتراضي_فيسيت": "jmespath.visitor.Visitor.default_visit",
    "جيمس_باث_فيسيتور_فيسيتور_فيسيت": "jmespath.visitor.Visitor.visit",
    "جيمس_باث_كومبات_جلب_ميثودس": "jmespath.compat.get_methods",
    "جيمس_باث_كومبات_ويث_ريبر_ميثود": "jmespath.compat.with_repr_method",
    "جيمس_باث_كومبات_ويث_نص_ميثود": "jmespath.compat.with_str_method",
    "جيمس_باث_كومبيل": "jmespath.compile",
    "جيمس_باث_ليكسير_ليكسير": "jmespath.lexer.Lexer",
    "جيمس_باث_ليكسير_ليكسير_توكينيز": "jmespath.lexer.Lexer.tokenize",
    "جيمس_باث_يكسيبتيونس_JMES_مسار_خطأ": "jmespath.exceptions.JMESPathError",
    "جيمس_باث_يكسيبتيونس_JMES_مسار_نوع_خطأ": "jmespath.exceptions.JMESPathTypeError",
    "جيمس_باث_يكسيبتيونس_اريتي_خطأ": "jmespath.exceptions.ArityError",
    "جيمس_باث_يكسيبتيونس_بارس_خطأ": "jmespath.exceptions.ParseError",
    "جيمس_باث_يكسيبتيونس_فارياديكت_اريتي_خطأ": "jmespath.exceptions.VariadictArityError",
    "جيمس_باث_يكسيبتيونس_ليكسير_خطأ": "jmespath.exceptions.LexerError",
    "جيمس_باث_يكسيبتيونس_ونكنون_فونكتيون_خطأ": "jmespath.exceptions.UnknownFunctionError",
    "جيمس_باث_يكسيبتيونس_يمبتي_يكسبريسيون_خطأ": "jmespath.exceptions.EmptyExpressionError",
    "جيمس_باث_يكسيبتيونس_ينكومبليت_يكسبريسيون_خطأ": "jmespath.exceptions.IncompleteExpressionError",
    "جيمس_باث_يكسيبتيونس_ينكومبليت_يكسبريسيون_خطأ_ضبط_يكسبريسيون": "jmespath.exceptions.IncompleteExpressionError.set_expression",
}

JMESPATH_CONSTS = {
}

IMPORT_MODULES = ['jmespath', 'jmespath.ast', 'jmespath.compat', 'jmespath.exceptions', 'jmespath.functions', 'jmespath.lexer', 'jmespath.parser', 'jmespath.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:jmespath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JMESPATH_HELP = [
    "# jmespath - استعلام JSON",
]

_JMESPATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jmespath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JMESPATH_CONSTS:
        return JMESPATH_CONSTS[word]
    if word in JMESPATH_FUNCS:
        return JMESPATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JMESPATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JMESPATH_TOKEN.sub(_jmespath_replace, text)
