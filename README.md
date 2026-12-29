Last updated: 2026-12-06

# مكتبة lumigo_core للغة APL

مكتبة lumigo_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lumigo_core`.

## التثبيت

```
عمار مكتبة تحميل lumigo_core
```

أو من داخل مشروعك:

```apl
استورد lumigo_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lumigo_core`، فلازم تكون متسطبة:

```
pip install lumigo-core
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 69، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوميجو_كور_بارسينج_وتيلس_بارس_تراك_يد` | `lumigo_core.parsing_utils.parse_trace_id` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ريكورسيف_جسون_اربط` | `lumigo_core.parsing_utils.recursive_json_join` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_جلب` | `lumigo_core.parsing_utils.safe_get` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_جلب_قائمة` | `lumigo_core.parsing_utils.safe_get_list` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_قسّم_جلب` | `lumigo_core.parsing_utils.safe_split_get` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_جسون` | `lumigo_core.parsing_utils.safe_key_from_json` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_كسمل` | `lumigo_core.parsing_utils.safe_key_from_xml` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_كويري` | `lumigo_core.parsing_utils.safe_key_from_query` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_نص_إلى_صف` | `lumigo_core.parsing_utils.str_to_tuple` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_نص_إلى_قائمة` | `lumigo_core.parsing_utils.str_to_list` | دالة |
| `لوميجو_كور_بارسينج_وتيلس_يكستراكت_فونكتيون_اسم_فروم_ارن` | `lumigo_core.parsing_utils.extract_function_name_from_arn` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_ابسينك_بارسير_ابسينك_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.appsync_parser.AppsyncEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_ابسينك_بارسير_ابسينك_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.appsync_parser.AppsyncEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير_يكستراكت_ينير_تريجيرس` | `lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser.extract_inner_triggers` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_حمّل_بالانسير_بارسير_حمّل_بالانسير_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.load_balancer_parser.LoadBalancerEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_حمّل_بالانسير_بارسير_حمّل_بالانسير_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.load_balancer_parser.LoadBalancerEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_دينامودب_بارسير_دينامو_DB_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.dynamodb_parser.DynamoDBEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_دينامودب_بارسير_دينامو_DB_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.dynamodb_parser.DynamoDBEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_س_3_بارسير_S_3_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.s3_parser.S3EventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_س_3_بارسير_S_3_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.s3_parser.S3EventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير_يكستراكت_ينير_ميساج` | `lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser.extract_inner_message` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير_ساف_يكستراكت_ميساج_يدس` | `lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser.safe_extract_message_ids` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كلاودواتش_بارسير_كلاودواتش_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.cloudwatch_parser.CloudwatchEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كلاودواتش_بارسير_كلاودواتش_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.cloudwatch_parser.CloudwatchEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كينيسيس_بارسير_كينيسيس_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.kinesis_parser.KinesisEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_كينيسيس_بارسير_كينيسيس_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.kinesis_parser.KinesisEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_بويلد_تريجير` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.build_trigger` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_شاولد_هاندل` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.should_handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_يكستراكت_ينير_تريجيرس` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.extract_inner_triggers` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_يكستراكت_ينير_ميساج` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.extract_inner_message` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير` | `lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير_هاندل` | `lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser.handle` | دالة |
| `لوميجو_كور_تريجيرس_يفينت_تريجير_بارس_تريجيرس` | `lumigo_core.triggers.event_trigger.parse_triggers` | دالة |
| `لوميجو_كور_تريجيرس_يفينت_تريجير_ريكورسيف_بارس_تريجير` | `lumigo_core.triggers.event_trigger.recursive_parse_trigger` | دالة |
| `لوميجو_كور_سكروبينج_لوميجو_دومبس` | `lumigo_core.scrubbing.lumigo_dumps` | دالة |
| `لوميجو_كور_سكروبينج_لوميجو_دومبس_ويث_كونتيكست` | `lumigo_core.scrubbing.lumigo_dumps_with_context` | دالة |
| `لوميجو_كور_سكروبينج_وميت_مفاتيح` | `lumigo_core.scrubbing.omit_keys` | دالة |
| `لوميجو_كور_كونفيجوراتيون_إنشاء_ريجيكس_فروم_قائمة` | `lumigo_core.configuration.create_regex_from_list` | دالة |
| `لوميجو_كور_كونفيجوراتيون_بارس_ريجيكس_فروم_ينف` | `lumigo_core.configuration.parse_regex_from_env` | دالة |
| `لوميجو_كور_كونفيجوراتيون_جلب_إعداد_صحيح` | `lumigo_core.configuration.get_config_int` | دالة |
| `لوميجو_كور_كونفيجوراتيون_ساف_بارس_ريجيكس_فروم_ينف` | `lumigo_core.configuration.safe_parse_regex_from_env` | دالة |
| `لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون` | `lumigo_core.configuration.CoreConfiguration` | دالة |
| `لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون_جلب_أقصى_ينتري_حجم` | `lumigo_core.configuration.CoreConfiguration.get_max_entry_size` | دالة |
| `لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون_حمّل_فروم_ينف_فارس` | `lumigo_core.configuration.CoreConfiguration.load_from_env_vars` | دالة |
| `لوميجو_كور_لوجير_جلب_لوجير` | `lumigo_core.logger.get_logger` | دالة |
| `لوميجو_كور_لوجير_هل_ديبوج` | `lumigo_core.logger.is_debug` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_اسي_إلى_نص` | `lumigo_core.lumigo_utils.ascii_to_string` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_اوس_فرّغ` | `lumigo_core.lumigo_utils.aws_dump` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_جسون_ينكودير` | `lumigo_core.lumigo_utils.JsonEncoder` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_جسون_ينكودير_افتراضي` | `lumigo_core.lumigo_utils.JsonEncoder.default` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_جلب_كورينت_مس_وقت` | `lumigo_core.lumigo_utils.get_current_ms_time` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_ديسيمال_ينكودير` | `lumigo_core.lumigo_utils.DecimalEncoder` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_ديسيمال_ينكودير_افتراضي` | `lumigo_core.lumigo_utils.DecimalEncoder.default` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_مد_5_هاش` | `lumigo_core.lumigo_utils.md5hash` | دالة |
| `لوميجو_كور_لوميجو_وتيلس_هل_رقم_قائمة` | `lumigo_core.lumigo_utils.is_number_list` | دالة |
| `لوميجو_كور_ليبس_كسملتوديكت_بارس` | `lumigo_core.libs.xmltodict.parse` | دالة |
| `لوميجو_كور_ليبس_كسملتوديكت_بارسينج_ينتيروبتيد` | `lumigo_core.libs.xmltodict.ParsingInterrupted` | دالة |
| `لوميجو_كور_ليبس_كسملتوديكت_ونبارس` | `lumigo_core.libs.xmltodict.unparse` | دالة |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير_MAGIC_يدينتيفير` | `lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser.MAGIC_IDENTIFIER` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_API` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.API` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ARN` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.ARN` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_HTTP_ميثود` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.HTTP_METHOD` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_SHARD_ID` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.SHARD_ID` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_STAGE` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.STAGE` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_TOTAL_SIZE` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.TOTAL_SIZE` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_USER_AGENT` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.USER_AGENT` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_بوتستراب_سيرفيرس` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.BOOTSTRAP_SERVERS` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_تريجير_كريتيون_TIME` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.TRIGGER_CREATION_TIME` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ديتيل_TYPE` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.DETAIL_TYPE` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريجيون` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.REGION` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريساورك` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.RESOURCE` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريكوردس_NUM` | `lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.RECORDS_NUM` | ثابت |
| `لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير_MAGIC_يدينتيفير` | `lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser.MAGIC_IDENTIFIER` | ثابت |
| `لوميجو_كور_سكروبينج_ترونكات_سوفيكس` | `lumigo_core.scrubbing.TRUNCATE_SUFFIX` | ثابت |
| `لوميجو_كور_سكروبينج_لوميجو_سيكريت_ماسكينج_REGEX` | `lumigo_core.scrubbing.LUMIGO_SECRET_MASKING_REGEX` | ثابت |
| `لوميجو_كور_سكروبينج_لوميجو_سيكريت_ماسكينج_REGEX_باكوارد_COMP` | `lumigo_core.scrubbing.LUMIGO_SECRET_MASKING_REGEX_BACKWARD_COMP` | ثابت |
| `لوميجو_كور_سكروبينج_ماسكيد_سيكريت` | `lumigo_core.scrubbing.MASKED_SECRET` | ثابت |
| `لوميجو_كور_سكروبينج_مانوال_تراسيس_KEY` | `lumigo_core.scrubbing.MANUAL_TRACES_KEY` | ثابت |
| `لوميجو_كور_سكروبينج_يكسيكوتيون_TAGS_KEY` | `lumigo_core.scrubbing.EXECUTION_TAGS_KEY` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_افتراضي_MAX_ENTRY_SIZE` | `lumigo_core.configuration.DEFAULT_MAX_ENTRY_SIZE` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_ALL_MAGIC_نص` | `lumigo_core.configuration.MASKING_ALL_MAGIC_STRING` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_QUERY_بارامس` | `lumigo_core.configuration.MASKING_REGEX_HTTP_QUERY_PARAMS` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريسبونس_بوديس` | `lumigo_core.configuration.MASKING_REGEX_HTTP_RESPONSE_BODIES` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريسبونس_هيديرس` | `lumigo_core.configuration.MASKING_REGEX_HTTP_RESPONSE_HEADERS` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريكويست_بوديس` | `lumigo_core.configuration.MASKING_REGEX_HTTP_REQUEST_BODIES` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريكويست_هيديرس` | `lumigo_core.configuration.MASKING_REGEX_HTTP_REQUEST_HEADERS` | ثابت |
| `لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_ينفيرونمينت` | `lumigo_core.configuration.MASKING_REGEX_ENVIRONMENT` | ثابت |
| `لوميجو_كور_لوجير_LOG_فورمات` | `lumigo_core.logger.LOG_FORMAT` | ثابت |
