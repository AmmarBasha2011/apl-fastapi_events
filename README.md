Last updated: 2026-12-06

# مكتبة fastapi_events للغة APL

مكتبة fastapi_events للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_events`.

## التثبيت

```
عمار مكتبة تحميل fastapi_events
```

أو من داخل مشروعك:

```apl
استورد fastapi_events
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_events`، فلازم تكون متسطبة:

```
pip install fastapi-events
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 53، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_يفينتس_ديسباتشير_ديسباتش` | `fastapi_events.dispatcher.dispatch` | دالة |
| `فاستابي_يفينتس_ريجيستري_أساس_أساس_يفينت_بيلود_ستشيما_ريجيستري` | `fastapi_events.registry.base.BaseEventPayloadSchemaRegistry` | دالة |
| `فاستابي_يفينتس_ريجيستري_أساس_أساس_يفينت_بيلود_ستشيما_ريجيستري_ريجيستير` | `fastapi_events.registry.base.BaseEventPayloadSchemaRegistry.register` | دالة |
| `فاستابي_يفينتس_ريجيستري_بيلود_ستشيما_يفينت_بيلود_ستشيما_ريجيستري` | `fastapi_events.registry.payload_schema.EventPayloadSchemaRegistry` | دالة |
| `فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار` | `fastapi_events.middleware.EventHandlerASGIMiddleware` | دالة |
| `فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ديريجيستير_هاندليرس` | `fastapi_events.middleware.EventHandlerASGIMiddleware.deregister_handlers` | دالة |
| `فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ريجيستير_هاندليرس` | `fastapi_events.middleware.EventHandlerASGIMiddleware.register_handlers` | دالة |
| `فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_ريس_ريق_دورة_كتكس` | `fastapi_events.middleware.EventHandlerASGIMiddleware.res_req_cycle_ctx` | دالة |
| `فاستابي_يفينتس_ميدليوار_يفينت_هاندلير_ASGI_ميدليوار_يفينت_ستور_كتكس` | `fastapi_events.middleware.EventHandlerASGIMiddleware.event_store_ctx` | دالة |
| `فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير` | `fastapi_events.handlers.base.BaseEventHandler` | دالة |
| `فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير_هاندل` | `fastapi_events.handlers.base.BaseEventHandler.handle` | دالة |
| `فاستابي_يفينتس_هاندليرس_أساس_أساس_يفينت_هاندلير_هاندل_كثير` | `fastapi_events.handlers.base.BaseEventHandler.handle_many` | دالة |
| `فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير` | `fastapi_events.handlers.aws.SQSForwardHandler` | دالة |
| `فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_جينيرات_يد` | `fastapi_events.handlers.aws.SQSForwardHandler.generate_id` | دالة |
| `فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_فورمات_ميساج` | `fastapi_events.handlers.aws.SQSForwardHandler.format_message` | دالة |
| `فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_هاندل` | `fastapi_events.handlers.aws.SQSForwardHandler.handle` | دالة |
| `فاستابي_يفينتس_هاندليرس_اوس_SQS_فوروارد_هاندلير_هاندل_كثير` | `fastapi_events.handlers.aws.SQSForwardHandler.handle_many` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_جلب_بارام_سوب_ديبيندانت` | `fastapi_events.handlers.local.get_param_sub_dependant` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_جلب_تيبيد_انوتاتيون` | `fastapi_events.handlers.local.get_typed_annotation` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_جلب_تيبيد_سيجناتور` | `fastapi_events.handlers.local.get_typed_signature` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_جلب_ديبيندانت` | `fastapi_events.handlers.local.get_dependant` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_ديبيندانت` | `fastapi_events.handlers.local.Dependant` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_ديبيندس` | `fastapi_events.handlers.local.Depends` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_سولف_ديبيندينسيس` | `fastapi_events.handlers.local.solve_dependencies` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير` | `fastapi_events.handlers.local.LocalHandler` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير_ريجيستير` | `fastapi_events.handlers.local.LocalHandler.register` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_لوكال_هاندلير_هاندل` | `fastapi_events.handlers.local.LocalHandler.handle` | دالة |
| `فاستابي_يفينتس_هاندليرس_لوكال_يفالوات_فورواردريف` | `fastapi_events.handlers.local.evaluate_forwardref` | دالة |
| `فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير` | `fastapi_events.handlers.null.NullHandler` | دالة |
| `فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير_هاندل` | `fastapi_events.handlers.null.NullHandler.handle` | دالة |
| `فاستابي_يفينتس_هاندليرس_نول_نول_هاندلير_هاندل_كثير` | `fastapi_events.handlers.null.NullHandler.handle_many` | دالة |
| `فاستابي_يفينتس_هاندليرس_يتشو_يتشو_هاندلير` | `fastapi_events.handlers.echo.EchoHandler` | دالة |
| `فاستابي_يفينتس_هاندليرس_يتشو_يتشو_هاندلير_هاندل` | `fastapi_events.handlers.echo.EchoHandler.handle` | دالة |
| `فاستابي_يفينتس_وتيل_اتريبوتيس_سبان_اتريبوتيس` | `fastapi_events.otel.attributes.SpanAttributes` | دالة |
| `فاستابي_يفينتس_وتيل_بروباجات_دومي_يكستراكت` | `fastapi_events.otel.propagate.dummy.extract` | دالة |
| `فاستابي_يفينتس_وتيل_بروباجات_دومي_ينجيكت` | `fastapi_events.otel.propagate.dummy.inject` | دالة |
| `فاستابي_يفينتس_وتيل_تراك_دومي_تراسير` | `fastapi_events.otel.trace.dummy.Tracer` | دالة |
| `فاستابي_يفينتس_وتيل_تراك_دومي_تراسير_بدء_اس_كورينت_سبان` | `fastapi_events.otel.trace.dummy.Tracer.start_as_current_span` | دالة |
| `فاستابي_يفينتس_وتيل_تراك_دومي_تراسير_بدء_سبان` | `fastapi_events.otel.trace.dummy.Tracer.start_span` | دالة |
| `فاستابي_يفينتس_وتيل_تراك_دومي_سبان` | `fastapi_events.otel.trace.dummy.Span` | دالة |
| `فاستابي_يفينتس_وتيل_تراك_دومي_سبان_كيند` | `fastapi_events.otel.trace.dummy.SpanKind` | دالة |
| `فاستابي_يفينتس_وتيل_وتيلس_إنشاء_سبان_فور_ديسباتش_فن` | `fastapi_events.otel.utils.create_span_for_dispatch_fn` | دالة |
| `فاستابي_يفينتس_وتيل_وتيلس_إنشاء_سبان_فور_هاندل_فن` | `fastapi_events.otel.utils.create_span_for_handle_fn` | دالة |
| `فاستابي_يفينتس_وتيل_وتيلس_يمبتي_سبان` | `fastapi_events.otel.utils.empty_span` | دالة |
| `فاستابي_يفينتس_وتيل_وتيلس_ينجيكت_تراسيبارينت` | `fastapi_events.otel.utils.inject_traceparent` | دالة |
| `فاستابي_يفينتس_وتيلس_سترتوبول` | `fastapi_events.utils.strtobool` | دالة |
| `فاستابي_يفينتس_وتيلس_مقطع` | `fastapi_events.utils.chunk` | دالة |
| `فاستابي_يفينتس_يرورس_فاستابي_يفينت_خطأ` | `fastapi_events.errors.FastapiEventError` | دالة |
| `فاستابي_يفينتس_يرورس_كونفيجوراتيون_خطأ` | `fastapi_events.errors.ConfigurationError` | دالة |
| `فاستابي_يفينتس_يرورس_مولتيبل_بيلودس_ديتيكتيد_دورينج_ديسباتش` | `fastapi_events.errors.MultiplePayloadsDetectedDuringDispatch` | دالة |
| `فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_خطأ` | `fastapi_events.errors.MissingEventNameError` | دالة |
| `فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_دورينج_ديسباتش` | `fastapi_events.errors.MissingEventNameDuringDispatch` | دالة |
| `فاستابي_يفينتس_يرورس_ميسينج_يفينت_اسم_دورينج_ريجيستراتيون` | `fastapi_events.errors.MissingEventNameDuringRegistration` | دالة |
| `فاستابي_يفينتس_ديسباتشير_HAS_بيدانتيك` | `fastapi_events.dispatcher.HAS_PYDANTIC` | ثابت |
| `فاستابي_يفينتس_ديسباتشير_IS_بيدانتيك_V1` | `fastapi_events.dispatcher.IS_PYDANTIC_V1` | ثابت |
| `فاستابي_يفينتس_ديسباتشير_فاستابي_يفينتس_ديسابل_ديسباتش_ENV_VAR` | `fastapi_events.dispatcher.FASTAPI_EVENTS_DISABLE_DISPATCH_ENV_VAR` | ثابت |
| `فاستابي_يفينتس_كونستانتس_فاستابي_يفينتس_USE_SPAN_لينكينج_ENV_VAR` | `fastapi_events.constants.FASTAPI_EVENTS_USE_SPAN_LINKING_ENV_VAR` | ثابت |
| `فاستابي_يفينتس_كونستانتس_فاستابي_يفينتس_ديسابل_ديسباتش_ENV_VAR` | `fastapi_events.constants.FASTAPI_EVENTS_DISABLE_DISPATCH_ENV_VAR` | ثابت |
| `فاستابي_يفينتس_وتيل_HAS_OTEL_ينستاليد` | `fastapi_events.otel.HAS_OTEL_INSTALLED` | ثابت |
| `فاستابي_يفينتس_وتيل_اتريبوتيس_سبان_اتريبوتيس_هاندلير` | `fastapi_events.otel.attributes.SpanAttributes.HANDLER` | ثابت |
| `فاستابي_يفينتس_وتيل_بروباجات_HAS_OTEL_ينستاليد` | `fastapi_events.otel.propagate.HAS_OTEL_INSTALLED` | ثابت |
| `فاستابي_يفينتس_وتيل_تراك_HAS_OTEL_ينستاليد` | `fastapi_events.otel.trace.HAS_OTEL_INSTALLED` | ثابت |
| `فاستابي_يفينتس_وتيل_وتيلس_HAS_OTEL_ينستاليد` | `fastapi_events.otel.utils.HAS_OTEL_INSTALLED` | ثابت |
| `فاستابي_يفينتس_وتيل_وتيلس_USE_SPAN_لينكينج_افتراضي_VALUE` | `fastapi_events.otel.utils.USE_SPAN_LINKING_DEFAULT_VALUE` | ثابت |
| `فاستابي_يفينتس_وتيل_وتيلس_فاستابي_يفينتس_USE_SPAN_لينكينج_ENV_VAR` | `fastapi_events.otel.utils.FASTAPI_EVENTS_USE_SPAN_LINKING_ENV_VAR` | ثابت |
