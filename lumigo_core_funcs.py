"""مولّد تلقائياً — مكتبة lumigo_core لـ APL.

مكتبة lumigo_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lumigo_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUMIGO_CORE_FUNCS = {
    "لوميجو_كور_بارسينج_وتيلس_بارس_تراك_يد": "lumigo_core.parsing_utils.parse_trace_id",
    "لوميجو_كور_بارسينج_وتيلس_ريكورسيف_جسون_اربط": "lumigo_core.parsing_utils.recursive_json_join",
    "لوميجو_كور_بارسينج_وتيلس_ساف_جلب": "lumigo_core.parsing_utils.safe_get",
    "لوميجو_كور_بارسينج_وتيلس_ساف_جلب_قائمة": "lumigo_core.parsing_utils.safe_get_list",
    "لوميجو_كور_بارسينج_وتيلس_ساف_قسّم_جلب": "lumigo_core.parsing_utils.safe_split_get",
    "لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_جسون": "lumigo_core.parsing_utils.safe_key_from_json",
    "لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_كسمل": "lumigo_core.parsing_utils.safe_key_from_xml",
    "لوميجو_كور_بارسينج_وتيلس_ساف_مفتاح_فروم_كويري": "lumigo_core.parsing_utils.safe_key_from_query",
    "لوميجو_كور_بارسينج_وتيلس_نص_إلى_صف": "lumigo_core.parsing_utils.str_to_tuple",
    "لوميجو_كور_بارسينج_وتيلس_نص_إلى_قائمة": "lumigo_core.parsing_utils.str_to_list",
    "لوميجو_كور_بارسينج_وتيلس_يكستراكت_فونكتيون_اسم_فروم_ارن": "lumigo_core.parsing_utils.extract_function_name_from_arn",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_ابسينك_بارسير_ابسينك_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.appsync_parser.AppsyncEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_ابسينك_بارسير_ابسينك_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.appsync_parser.AppsyncEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_ابيجو_بارسير_ابي_جاتيوي_يفينت_تريجير_بارسير_يكستراكت_ينير_تريجيرس": "lumigo_core.triggers.trigger_parsing.apigw_parser.ApiGatewayEventTriggerParser.extract_inner_triggers",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_حمّل_بالانسير_بارسير_حمّل_بالانسير_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.load_balancer_parser.LoadBalancerEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_حمّل_بالانسير_بارسير_حمّل_بالانسير_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.load_balancer_parser.LoadBalancerEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_دينامودب_بارسير_دينامو_DB_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.dynamodb_parser.DynamoDBEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_دينامودب_بارسير_دينامو_DB_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.dynamodb_parser.DynamoDBEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_س_3_بارسير_S_3_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.s3_parser.S3EventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_س_3_بارسير_S_3_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.s3_parser.S3EventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سقس_بارسير_سقس_يفينت_تريجير_بارسير_يكستراكت_ينير_ميساج": "lumigo_core.triggers.trigger_parsing.sqs_parser.SqsEventTriggerParser.extract_inner_message",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير_ساف_يكستراكت_ميساج_يدس": "lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser.safe_extract_message_ids",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كافكا_بارسير_كافكا_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.kafka_parser.KafkaEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كلاودواتش_بارسير_كلاودواتش_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.cloudwatch_parser.CloudwatchEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كلاودواتش_بارسير_كلاودواتش_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.cloudwatch_parser.CloudwatchEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كينيسيس_بارسير_كينيسيس_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.kinesis_parser.KinesisEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_كينيسيس_بارسير_كينيسيس_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.kinesis_parser.KinesisEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_بويلد_تريجير": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.build_trigger",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_شاولد_هاندل": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.should_handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_يكستراكت_ينير_تريجيرس": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.extract_inner_triggers",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يفينت_تريجير_بارسير_يكستراكت_ينير_ميساج": "lumigo_core.triggers.trigger_parsing.event_trigger_base.EventTriggerParser.extract_inner_message",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير": "lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير_هاندل": "lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser.handle",
    "لوميجو_كور_تريجيرس_يفينت_تريجير_بارس_تريجيرس": "lumigo_core.triggers.event_trigger.parse_triggers",
    "لوميجو_كور_تريجيرس_يفينت_تريجير_ريكورسيف_بارس_تريجير": "lumigo_core.triggers.event_trigger.recursive_parse_trigger",
    "لوميجو_كور_سكروبينج_لوميجو_دومبس": "lumigo_core.scrubbing.lumigo_dumps",
    "لوميجو_كور_سكروبينج_لوميجو_دومبس_ويث_كونتيكست": "lumigo_core.scrubbing.lumigo_dumps_with_context",
    "لوميجو_كور_سكروبينج_وميت_مفاتيح": "lumigo_core.scrubbing.omit_keys",
    "لوميجو_كور_كونفيجوراتيون_إنشاء_ريجيكس_فروم_قائمة": "lumigo_core.configuration.create_regex_from_list",
    "لوميجو_كور_كونفيجوراتيون_بارس_ريجيكس_فروم_ينف": "lumigo_core.configuration.parse_regex_from_env",
    "لوميجو_كور_كونفيجوراتيون_جلب_إعداد_صحيح": "lumigo_core.configuration.get_config_int",
    "لوميجو_كور_كونفيجوراتيون_ساف_بارس_ريجيكس_فروم_ينف": "lumigo_core.configuration.safe_parse_regex_from_env",
    "لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون": "lumigo_core.configuration.CoreConfiguration",
    "لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون_جلب_أقصى_ينتري_حجم": "lumigo_core.configuration.CoreConfiguration.get_max_entry_size",
    "لوميجو_كور_كونفيجوراتيون_كور_كونفيجوراتيون_حمّل_فروم_ينف_فارس": "lumigo_core.configuration.CoreConfiguration.load_from_env_vars",
    "لوميجو_كور_لوجير_جلب_لوجير": "lumigo_core.logger.get_logger",
    "لوميجو_كور_لوجير_هل_ديبوج": "lumigo_core.logger.is_debug",
    "لوميجو_كور_لوميجو_وتيلس_اسي_إلى_نص": "lumigo_core.lumigo_utils.ascii_to_string",
    "لوميجو_كور_لوميجو_وتيلس_اوس_فرّغ": "lumigo_core.lumigo_utils.aws_dump",
    "لوميجو_كور_لوميجو_وتيلس_جسون_ينكودير": "lumigo_core.lumigo_utils.JsonEncoder",
    "لوميجو_كور_لوميجو_وتيلس_جسون_ينكودير_افتراضي": "lumigo_core.lumigo_utils.JsonEncoder.default",
    "لوميجو_كور_لوميجو_وتيلس_جلب_كورينت_مس_وقت": "lumigo_core.lumigo_utils.get_current_ms_time",
    "لوميجو_كور_لوميجو_وتيلس_ديسيمال_ينكودير": "lumigo_core.lumigo_utils.DecimalEncoder",
    "لوميجو_كور_لوميجو_وتيلس_ديسيمال_ينكودير_افتراضي": "lumigo_core.lumigo_utils.DecimalEncoder.default",
    "لوميجو_كور_لوميجو_وتيلس_مد_5_هاش": "lumigo_core.lumigo_utils.md5hash",
    "لوميجو_كور_لوميجو_وتيلس_هل_رقم_قائمة": "lumigo_core.lumigo_utils.is_number_list",
    "لوميجو_كور_ليبس_كسملتوديكت_بارس": "lumigo_core.libs.xmltodict.parse",
    "لوميجو_كور_ليبس_كسملتوديكت_بارسينج_ينتيروبتيد": "lumigo_core.libs.xmltodict.ParsingInterrupted",
    "لوميجو_كور_ليبس_كسملتوديكت_ونبارس": "lumigo_core.libs.xmltodict.unparse",
}

LUMIGO_CORE_CONSTS = {
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_سنس_بارسير_سنس_يفينت_تريجير_بارسير_MAGIC_يدينتيفير": "lumigo_core.triggers.trigger_parsing.sns_parser.SnsEventTriggerParser.MAGIC_IDENTIFIER",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_API": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.API",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ARN": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.ARN",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_HTTP_ميثود": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.HTTP_METHOD",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_SHARD_ID": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.SHARD_ID",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_STAGE": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.STAGE",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_TOTAL_SIZE": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.TOTAL_SIZE",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_USER_AGENT": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.USER_AGENT",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_بوتستراب_سيرفيرس": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.BOOTSTRAP_SERVERS",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_تريجير_كريتيون_TIME": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.TRIGGER_CREATION_TIME",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ديتيل_TYPE": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.DETAIL_TYPE",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريجيون": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.REGION",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريساورك": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.RESOURCE",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينت_تريجير_أساس_يكسترا_مفاتيح_ريكوردس_NUM": "lumigo_core.triggers.trigger_parsing.event_trigger_base.ExtraKeys.RECORDS_NUM",
    "لوميجو_كور_تريجيرس_تريجير_بارسينج_يفينتبريدج_بارسير_يفينتبريدج_يفينت_تريجير_بارسير_MAGIC_يدينتيفير": "lumigo_core.triggers.trigger_parsing.eventbridge_parser.EventbridgeEventTriggerParser.MAGIC_IDENTIFIER",
    "لوميجو_كور_سكروبينج_ترونكات_سوفيكس": "lumigo_core.scrubbing.TRUNCATE_SUFFIX",
    "لوميجو_كور_سكروبينج_لوميجو_سيكريت_ماسكينج_REGEX": "lumigo_core.scrubbing.LUMIGO_SECRET_MASKING_REGEX",
    "لوميجو_كور_سكروبينج_لوميجو_سيكريت_ماسكينج_REGEX_باكوارد_COMP": "lumigo_core.scrubbing.LUMIGO_SECRET_MASKING_REGEX_BACKWARD_COMP",
    "لوميجو_كور_سكروبينج_ماسكيد_سيكريت": "lumigo_core.scrubbing.MASKED_SECRET",
    "لوميجو_كور_سكروبينج_مانوال_تراسيس_KEY": "lumigo_core.scrubbing.MANUAL_TRACES_KEY",
    "لوميجو_كور_سكروبينج_يكسيكوتيون_TAGS_KEY": "lumigo_core.scrubbing.EXECUTION_TAGS_KEY",
    "لوميجو_كور_كونفيجوراتيون_افتراضي_MAX_ENTRY_SIZE": "lumigo_core.configuration.DEFAULT_MAX_ENTRY_SIZE",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_ALL_MAGIC_نص": "lumigo_core.configuration.MASKING_ALL_MAGIC_STRING",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_QUERY_بارامس": "lumigo_core.configuration.MASKING_REGEX_HTTP_QUERY_PARAMS",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريسبونس_بوديس": "lumigo_core.configuration.MASKING_REGEX_HTTP_RESPONSE_BODIES",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريسبونس_هيديرس": "lumigo_core.configuration.MASKING_REGEX_HTTP_RESPONSE_HEADERS",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريكويست_بوديس": "lumigo_core.configuration.MASKING_REGEX_HTTP_REQUEST_BODIES",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_HTTP_ريكويست_هيديرس": "lumigo_core.configuration.MASKING_REGEX_HTTP_REQUEST_HEADERS",
    "لوميجو_كور_كونفيجوراتيون_ماسكينج_REGEX_ينفيرونمينت": "lumigo_core.configuration.MASKING_REGEX_ENVIRONMENT",
    "لوميجو_كور_لوجير_LOG_فورمات": "lumigo_core.logger.LOG_FORMAT",
}

IMPORT_MODULES = ['lumigo_core', 'lumigo_core.configuration', 'lumigo_core.libs.xmltodict', 'lumigo_core.logger', 'lumigo_core.lumigo_utils', 'lumigo_core.parsing_utils', 'lumigo_core.scrubbing', 'lumigo_core.triggers.event_trigger', 'lumigo_core.triggers.trigger_parsing.apigw_parser', 'lumigo_core.triggers.trigger_parsing.appsync_parser', 'lumigo_core.triggers.trigger_parsing.cloudwatch_parser', 'lumigo_core.triggers.trigger_parsing.dynamodb_parser', 'lumigo_core.triggers.trigger_parsing.event_trigger_base', 'lumigo_core.triggers.trigger_parsing.eventbridge_parser', 'lumigo_core.triggers.trigger_parsing.kafka_parser', 'lumigo_core.triggers.trigger_parsing.kinesis_parser', 'lumigo_core.triggers.trigger_parsing.load_balancer_parser', 'lumigo_core.triggers.trigger_parsing.s3_parser', 'lumigo_core.triggers.trigger_parsing.sns_parser', 'lumigo_core.triggers.trigger_parsing.sqs_parser']
IMPORT_CHECK = r"(?<![\w.])(?:lumigo_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUMIGO_CORE_HELP = [
    "# lumigo_core - مكتبة lumigo_core للغة APL",
]

_LUMIGO_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lumigo_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUMIGO_CORE_CONSTS:
        return LUMIGO_CORE_CONSTS[word]
    if word in LUMIGO_CORE_FUNCS:
        return LUMIGO_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUMIGO_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUMIGO_CORE_TOKEN.sub(_lumigo_core_replace, text)
