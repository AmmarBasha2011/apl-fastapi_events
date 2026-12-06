"""مولّد تلقائياً — مكتبة fastapi_events لـ APL.

مكتبة fastapi_events للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_events، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_EVENTS_FUNCS = {
    "فاستابي_يفينتس_ديسباتشير_ديسباتش": "fastapi_events.dispatcher.dispatch",
    "فاستابي_يفينتس_ريجيستري_أساس_أساس_يفينت_بيلود_ستشيما_ريجيستري": "fastapi_events.registry.base.BaseEventPayloadSchemaRegistry",
    "فاستابي_يفينتس_ريجيستري_أساس_أساس_يفينت_بيلود_ستشيما_ريجيستري_ريجيستير": "fastapi_events.registry.base.BaseEventPayloadSchemaRegistry.register",
    "فاستابي_يفينتس_ريجيستري_بيلود_ستشيما_يفينت_بيلود_ستشيما_ريجيستري": "fastapi_events.registry.payload_schema.EventPayloadSchemaRegistry",
    "فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار": "fastapi_events.middleware.EventHandlerASGIMiddleware",
    "فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ديريجيستير_هاندليرس": "fastapi_events.middleware.EventHandlerASGIMiddleware.deregister_handlers",
    "فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ريجيستير_هاندليرس": "fastapi_events.middleware.EventHandlerASGIMiddleware.register_handlers",
    "فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ريس_ريق_دورة_كتكس": "fastapi_events.middleware.EventHandlerASGIMiddleware.res_req_cycle_ctx",
    "فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_يفينت_ستور_كتكس": "fastapi_events.middleware.EventHandlerASGIMiddleware.event_store_ctx",
    "فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير": "fastapi_events.handlers.base.BaseEventHandler",
    "فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير_هاندل": "fastapi_events.handlers.base.BaseEventHandler.handle",
    "فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير_هاندل_كثير": "fastapi_events.handlers.base.BaseEventHandler.handle_many",
    "فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير": "fastapi_events.handlers.aws.SQSForwardHandler",
    "فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_جينيرات_يد": "fastapi_events.handlers.aws.SQSForwardHandler.generate_id",
    "فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_فورمات_ميساج": "fastapi_events.handlers.aws.SQSForwardHandler.format_message",
    "فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_هاندل": "fastapi_events.handlers.aws.SQSForwardHandler.handle",
    "فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_هاندل_كثير": "fastapi_events.handlers.aws.SQSForwardHandler.handle_many",
    "فاستابي_يفينتس_هاندليرس_لوكال_جلب_بارام_سوب_ديبيندانت": "fastapi_events.handlers.local.get_param_sub_dependant",
    "فاستابي_يفينتس_هاندليرس_لوكال_جلب_تيبيد_انوتاتيون": "fastapi_events.handlers.local.get_typed_annotation",
    "فاستابي_يفينتس_هاندليرس_لوكال_جلب_تيبيد_سيجناتور": "fastapi_events.handlers.local.get_typed_signature",
    "فاستابي_يفينتس_هاندليرس_لوكال_جلب_ديبيندانت": "fastapi_events.handlers.local.get_dependant",
    "فاستابي_يفينتس_هاندليرس_لوكال_ديبيندانت": "fastapi_events.handlers.local.Dependant",
    "فاستابي_يفينتس_هاندليرس_لوكال_ديبيندس": "fastapi_events.handlers.local.Depends",
    "فاستابي_يفينتس_هاندليرس_لوكال_سولف_ديبيندينسيس": "fastapi_events.handlers.local.solve_dependencies",
    "فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير": "fastapi_events.handlers.local.LocalHandler",
    "فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير_ريجيستير": "fastapi_events.handlers.local.LocalHandler.register",
    "فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير_هاندل": "fastapi_events.handlers.local.LocalHandler.handle",
    "فاستابي_يفينتس_هاندليرس_لوكال_يفالوات_فورواردريف": "fastapi_events.handlers.local.evaluate_forwardref",
    "فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير": "fastapi_events.handlers.null.NullHandler",
    "فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير_هاندل": "fastapi_events.handlers.null.NullHandler.handle",
    "فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير_هاندل_كثير": "fastapi_events.handlers.null.NullHandler.handle_many",
    "فاستابي_يفينتس_هاندليرس_يتشو_يتشو_هاندلير": "fastapi_events.handlers.echo.EchoHandler",
    "فاستابي_يفينتس_هاندليرس_يتشو_يتشو_هاندلير_هاندل": "fastapi_events.handlers.echo.EchoHandler.handle",
    "فاستابي_يفينتس_وتيل_اتريبوتيس_سبان_اتريبوتيس": "fastapi_events.otel.attributes.SpanAttributes",
    "فاستابي_يفينتس_وتيل_بروباجات_دومي_يكستراكت": "fastapi_events.otel.propagate.dummy.extract",
    "فاستابي_يفينتس_وتيل_بروباجات_دومي_ينجيكت": "fastapi_events.otel.propagate.dummy.inject",
    "فاستابي_يفينتس_وتيل_تراك_دومي_تراسير": "fastapi_events.otel.trace.dummy.Tracer",
    "فاستابي_يفينتس_وتيل_تراك_دومي_تراسير_بدء_اس_كورينت_سبان": "fastapi_events.otel.trace.dummy.Tracer.start_as_current_span",
    "فاستابي_يفينتس_وتيل_تراك_دومي_تراسير_بدء_سبان": "fastapi_events.otel.trace.dummy.Tracer.start_span",
    "فاستابي_يفينتس_وتيل_تراك_دومي_سبان": "fastapi_events.otel.trace.dummy.Span",
    "فاستابي_يفينتس_وتيل_تراك_دومي_سبان_كيند": "fastapi_events.otel.trace.dummy.SpanKind",
    "فاستابي_يفينتس_وتيل_وتيلس_إنشاء_سبان_فور_ديسباتش_فن": "fastapi_events.otel.utils.create_span_for_dispatch_fn",
    "فاستابي_يفينتس_وتيل_وتيلس_إنشاء_سبان_فور_هاندل_فن": "fastapi_events.otel.utils.create_span_for_handle_fn",
    "فاستابي_يفينتس_وتيل_وتيلس_يمبتي_سبان": "fastapi_events.otel.utils.empty_span",
    "فاستابي_يفينتس_وتيل_وتيلس_ينجيكت_تراسيبارينت": "fastapi_events.otel.utils.inject_traceparent",
    "فاستابي_يفينتس_وتيلس_سترتوبول": "fastapi_events.utils.strtobool",
    "فاستابي_يفينتس_وتيلس_مقطع": "fastapi_events.utils.chunk",
    "فاستابي_يفينتس_يرورس_فاستابي_يفينت_خطأ": "fastapi_events.errors.FastapiEventError",
    "فاستابي_يفينتس_يرورس_كونفيجوراتيون_خطأ": "fastapi_events.errors.ConfigurationError",
    "فاستابي_يفينتس_يرورس_مولتيبل_بيلودس_ديتيكتيد_دورينج_ديسباتش": "fastapi_events.errors.MultiplePayloadsDetectedDuringDispatch",
    "فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_خطأ": "fastapi_events.errors.MissingEventNameError",
    "فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_دورينج_ديسباتش": "fastapi_events.errors.MissingEventNameDuringDispatch",
    "فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_دورينج_ريجيستراتيون": "fastapi_events.errors.MissingEventNameDuringRegistration",
}

FASTAPI_EVENTS_CONSTS = {
    "فاستابي_يفينتس_ديسباتشير_HAS_بيدانتيك": "fastapi_events.dispatcher.HAS_PYDANTIC",
    "فاستابي_يفينتس_ديسباتشير_IS_بيدانتيك_V1": "fastapi_events.dispatcher.IS_PYDANTIC_V1",
    "فاستابي_يفينتس_ديسباتشير_فاستابي_يفينتس_ديسابل_ديسباتش_ENV_VAR": "fastapi_events.dispatcher.FASTAPI_EVENTS_DISABLE_DISPATCH_ENV_VAR",
    "فاستابي_يفينتس_كونستانتس_فاستابي_يفينتس_USE_SPAN_لينكينج_ENV_VAR": "fastapi_events.constants.FASTAPI_EVENTS_USE_SPAN_LINKING_ENV_VAR",
    "فاستابي_يفينتس_كونستانتس_فاستابي_يفينتس_ديسابل_ديسباتش_ENV_VAR": "fastapi_events.constants.FASTAPI_EVENTS_DISABLE_DISPATCH_ENV_VAR",
    "فاستابي_يفينتس_وتيل_HAS_OTEL_ينستاليد": "fastapi_events.otel.HAS_OTEL_INSTALLED",
    "فاستابي_يفينتس_وتيل_اتريبوتيس_سبان_اتريبوتيس_هاندلير": "fastapi_events.otel.attributes.SpanAttributes.HANDLER",
    "فاستابي_يفينتس_وتيل_بروباجات_HAS_OTEL_ينستاليد": "fastapi_events.otel.propagate.HAS_OTEL_INSTALLED",
    "فاستابي_يفينتس_وتيل_تراك_HAS_OTEL_ينستاليد": "fastapi_events.otel.trace.HAS_OTEL_INSTALLED",
    "فاستابي_يفينتس_وتيل_وتيلس_HAS_OTEL_ينستاليد": "fastapi_events.otel.utils.HAS_OTEL_INSTALLED",
    "فاستابي_يفينتس_وتيل_وتيلس_USE_SPAN_لينكينج_افتراضي_VALUE": "fastapi_events.otel.utils.USE_SPAN_LINKING_DEFAULT_VALUE",
    "فاستابي_يفينتس_وتيل_وتيلس_فاستابي_يفينتس_USE_SPAN_لينكينج_ENV_VAR": "fastapi_events.otel.utils.FASTAPI_EVENTS_USE_SPAN_LINKING_ENV_VAR",
}

IMPORT_MODULES = ['fastapi_events', 'fastapi_events.constants', 'fastapi_events.dispatcher', 'fastapi_events.errors', 'fastapi_events.handlers.aws', 'fastapi_events.handlers.base', 'fastapi_events.handlers.echo', 'fastapi_events.handlers.local', 'fastapi_events.handlers.null', 'fastapi_events.middleware', 'fastapi_events.otel', 'fastapi_events.otel.attributes', 'fastapi_events.otel.propagate', 'fastapi_events.otel.propagate.dummy', 'fastapi_events.otel.trace', 'fastapi_events.otel.trace.dummy', 'fastapi_events.otel.utils', 'fastapi_events.registry.base', 'fastapi_events.registry.payload_schema', 'fastapi_events.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_events)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_EVENTS_HELP = [
    "# fastapi_events - مكتبة fastapi_events للغة APL",
]

_FASTAPI_EVENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_events_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_EVENTS_CONSTS:
        return FASTAPI_EVENTS_CONSTS[word]
    if word in FASTAPI_EVENTS_FUNCS:
        return FASTAPI_EVENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_EVENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_EVENTS_TOKEN.sub(_fastapi_events_replace, text)
