"""مولّد تلقائياً — مكتبة bentoml لـ APL.

نشر نماذج تعلم الآلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bentoml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BENTOML_FUNCS = {
    "بنتو_ابي_توكين_إنشاء": "bentoml.api_token.create",
    "بنتو_ابي_توكين_احذف": "bentoml.api_token.delete",
    "بنتو_ابي_توكين_جلب": "bentoml.api_token.get",
    "بنتو_ابي_توكين_قائمة": "bentoml.api_token.list",
    "بنتو_بدء_بدء_جربك_سيرفير": "bentoml.start.start_grpc_server",
    "بنتو_بدء_بدء_رونير_سيرفير": "bentoml.start.start_runner_server",
    "بنتو_بدء_بدء_هتب_سيرفير": "bentoml.start.start_http_server",
    "بنتو_بينتوس_احذف": "bentoml.bentos.delete",
    "بنتو_بينتوس_بوش": "bentoml.bentos.push",
    "بنتو_بينتوس_بول": "bentoml.bentos.pull",
    "بنتو_بينتوس_بويلد": "bentoml.bentos.build",
    "بنتو_بينتوس_بويلد_بينتوفيل": "bentoml.bentos.build_bentofile",
    "بنتو_بينتوس_جلب": "bentoml.bentos.get",
    "بنتو_بينتوس_سيرف": "bentoml.bentos.serve",
    "بنتو_بينتوس_قائمة": "bentoml.bentos.list",
    "بنتو_بينتوس_كونتينيريز": "bentoml.bentos.containerize",
    "بنتو_بينتوس_يكسبورت_بينتو": "bentoml.bentos.export_bento",
    "بنتو_بينتوس_يمبورت_بينتو": "bentoml.bentos.import_bento",
    "بنتو_جربك_وتيلس_إلى_هتب_ستاتوس": "bentoml.grpc.utils.to_http_status",
    "بنتو_جربك_وتيلس_بارس_ميثود_اسم": "bentoml.grpc.utils.parse_method_name",
    "بنتو_جربك_وتيلس_جربك_ستاتوس_كود": "bentoml.grpc.utils.grpc_status_code",
    "بنتو_جربك_وتيلس_حمّل_فروم_ملف": "bentoml.grpc.utils.load_from_file",
    "بنتو_جربك_وتيلس_فاليدات_بروتو_فيلدس": "bentoml.grpc.utils.validate_proto_fields",
    "بنتو_جربك_وتيلس_ميثود_اسم": "bentoml.grpc.utils.MethodName",
    "بنتو_جربك_وتيلس_وراب_ربك_هاندلير": "bentoml.grpc.utils.wrap_rpc_handler",
    "بنتو_جربك_ينتيرسيبتورس_اكسيس_اكسيس_سجل_سيرفير_ينتيرسيبتور": "bentoml.grpc.interceptors.access.AccessLogServerInterceptor",
    "بنتو_جربك_ينتيرسيبتورس_اكسيس_اكسيس_سجل_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "bentoml.grpc.interceptors.access.AccessLogServerInterceptor.intercept_service",
    "بنتو_جربك_ينتيرسيبتورس_بروميثيوس_بروميثيوس_سيرفير_ينتيرسيبتور": "bentoml.grpc.interceptors.prometheus.PrometheusServerInterceptor",
    "بنتو_جربك_ينتيرسيبتورس_بروميثيوس_بروميثيوس_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "bentoml.grpc.interceptors.prometheus.PrometheusServerInterceptor.intercept_service",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور": "bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_بدء_سبان": "bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.start_span",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ضبط_ريموت_كونتيكست": "bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.set_remote_context",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.intercept_service",
    "بنتو_ديبلويمينت_إنشاء": "bentoml.deployment.create",
    "بنتو_ديبلويمينت_ابلي": "bentoml.deployment.apply",
    "بنتو_ديبلويمينت_احذف": "bentoml.deployment.delete",
    "بنتو_ديبلويمينت_بدء": "bentoml.deployment.start",
    "بنتو_ديبلويمينت_تيرمينات": "bentoml.deployment.terminate",
    "بنتو_ديبلويمينت_جلب": "bentoml.deployment.get",
    "بنتو_ديبلويمينت_حدّث": "bentoml.deployment.update",
    "بنتو_ديبلويمينت_قائمة": "bentoml.deployment.list",
    "بنتو_سيرفير_HTTP_سيرفير": "bentoml.server.HTTPServer",
    "بنتو_سيرفير_HTTP_سيرفير_انتظار_ونتيل_ريدي": "bentoml.server.HTTPServer.wait_until_ready",
    "بنتو_سيرفير_HTTP_سيرفير_جلب_كلينت": "bentoml.server.HTTPServer.get_client",
    "بنتو_سيرفير_HTTP_سيرفير_كلينت": "bentoml.server.HTTPServer.client",
    "بنتو_سيرفير_جربك_سيرفير": "bentoml.server.GrpcServer",
    "بنتو_سيرفير_جربك_سيرفير_انتظار_ونتيل_ريدي": "bentoml.server.GrpcServer.wait_until_ready",
    "بنتو_سيرفير_سيرفير": "bentoml.server.Server",
    "بنتو_سيرفير_سيرفير_إيقاف": "bentoml.server.Server.stop",
    "بنتو_سيرفير_سيرفير_انتظار_ونتيل_ريدي": "bentoml.server.Server.wait_until_ready",
    "بنتو_سيرفير_سيرفير_بدء": "bentoml.server.Server.start",
    "بنتو_سيرفير_سيرفير_جلب_كلينت": "bentoml.server.Server.get_client",
    "بنتو_سيرفينج_إنشاء_واتشير": "bentoml.serving.create_watcher",
    "بنتو_سيرفينج_جد_تريتون_بيناري": "bentoml.serving.find_triton_binary",
    "بنتو_سيرفينج_سجل_جربكوي_ينستروكتيون": "bentoml.serving.log_grpcui_instruction",
    "بنتو_سيرفينج_سيرف_جربك_برودوكتيون": "bentoml.serving.serve_grpc_production",
    "بنتو_سيرفينج_سيرف_هتب_برودوكتيون": "bentoml.serving.serve_http_production",
    "بنتو_سيرفينج_سيرف_هتب_ديفيلوبمينت": "bentoml.serving.serve_http_development",
    "بنتو_سيرفينج_عند_سيرفيك_ديبلويمينت": "bentoml.serving.on_service_deployment",
    "بنتو_سيرفينج_كونستروكت_تيمياوتس_ارجس": "bentoml.serving.construct_timeouts_args",
    "بنتو_سيرفينج_كونستروكت_سل_ارجس": "bentoml.serving.construct_ssl_args",
    "بنتو_سيرفينج_ماك_ريلود_بلوجين": "bentoml.serving.make_reload_plugin",
    "بنتو_سيرفينج_ينسور_بروميثيوس_دير": "bentoml.serving.ensure_prometheus_dir",
    "بنتو_كونتينير_بويلد": "bentoml.container.build",
    "بنتو_كونتينير_جلب_كونتينيرفيل": "bentoml.container.get_containerfile",
    "بنتو_موديلس_إنشاء": "bentoml.models.create",
    "بنتو_موديلس_احذف": "bentoml.models.delete",
    "بنتو_موديلس_بوش": "bentoml.models.push",
    "بنتو_موديلس_بول": "bentoml.models.pull",
    "بنتو_موديلس_جلب": "bentoml.models.get",
    "بنتو_موديلس_قائمة": "bentoml.models.list",
    "بنتو_موديلس_يكسبورت_موديل": "bentoml.models.export_model",
    "بنتو_موديلس_يمبورت_موديل": "bentoml.models.import_model",
    "بنتو_يكسيبتيونس_API_ديبريكاتيد": "bentoml.exceptions.APIDeprecated",
    "بنتو_يكسيبتيونس_CLI_استثناء": "bentoml.exceptions.CLIException",
    "بنتو_يكسيبتيونس_باد_ينبوت": "bentoml.exceptions.BadInput",
    "بنتو_يكسيبتيونس_بينتو_ML_إعداد_استثناء": "bentoml.exceptions.BentoMLConfigException",
    "بنتو_يكسيبتيونس_بينتو_ML_استثناء": "bentoml.exceptions.BentoMLException",
    "بنتو_يكسيبتيونس_حالة_استثناء": "bentoml.exceptions.StateException",
    "بنتو_يكسيبتيونس_ريموت_استثناء": "bentoml.exceptions.RemoteException",
    "بنتو_يكسيبتيونس_سيرفير_حالة_استثناء": "bentoml.exceptions.ServerStateException",
    "بنتو_يكسيبتيونس_سيرفيك_ونافيلابل": "bentoml.exceptions.ServiceUnavailable",
    "بنتو_يكسيبتيونس_كلاود_REST_ابي_كلينت_خطأ": "bentoml.exceptions.CloudRESTApiClientError",
    "بنتو_يكسيبتيونس_ميسينج_ديبيندينسي_استثناء": "bentoml.exceptions.MissingDependencyException",
    "بنتو_يكسيبتيونس_نوت_فاوند": "bentoml.exceptions.NotFound",
    "بنتو_يكسيبتيونس_ونبروسيسابل_ينتيتي": "bentoml.exceptions.UnprocessableEntity",
    "بنتو_يكسيبتيونس_ونسيرفابل_استثناء": "bentoml.exceptions.UnservableException",
    "بنتو_يكسيبتيونس_يمبورت_سيرفيك_خطأ": "bentoml.exceptions.ImportServiceError",
    "بنتو_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "bentoml.exceptions.InternalServerError",
    "بنتو_يكسيبتيونس_ينفاليد_ارجومينت": "bentoml.exceptions.InvalidArgument",
}

BENTOML_CONSTS = {
    "بنتو_TYPE_تشيكينج": "bentoml.TYPE_CHECKING",
    "بنتو_بدء_API_سيرفير": "bentoml.start.API_SERVER",
    "بنتو_بدء_رونير": "bentoml.start.RUNNER",
    "بنتو_بدء_سكريبت_API_سيرفير": "bentoml.start.SCRIPT_API_SERVER",
    "بنتو_بدء_سكريبت_GRPC_API_سيرفير": "bentoml.start.SCRIPT_GRPC_API_SERVER",
    "بنتو_بدء_سكريبت_GRPC_بروميثيوس_سيرفير": "bentoml.start.SCRIPT_GRPC_PROMETHEUS_SERVER",
    "بنتو_بدء_سكريبت_رونير": "bentoml.start.SCRIPT_RUNNER",
    "بنتو_بدء_لاتيست_بروتوكول_فيرسيون": "bentoml.start.LATEST_PROTOCOL_VERSION",
    "بنتو_جربك_أنواع_TYPE_تشيكينج": "bentoml.grpc.types.TYPE_CHECKING",
    "بنتو_جربك_وتيلس_GRPC_كونتينت_TYPE": "bentoml.grpc.utils.GRPC_CONTENT_TYPE",
    "بنتو_جربك_وتيلس_TYPE_تشيكينج": "bentoml.grpc.utils.TYPE_CHECKING",
    "بنتو_جربك_وتيلس_لاتيست_بروتوكول_فيرسيون": "bentoml.grpc.utils.LATEST_PROTOCOL_VERSION",
    "بنتو_جربك_ينتيرسيبتورس_اكسيس_GRPC_كونتينت_TYPE": "bentoml.grpc.interceptors.access.GRPC_CONTENT_TYPE",
    "بنتو_جربك_ينتيرسيبتورس_اكسيس_TYPE_تشيكينج": "bentoml.grpc.interceptors.access.TYPE_CHECKING",
    "بنتو_جربك_ينتيرسيبتورس_بروميثيوس_TYPE_تشيكينج": "bentoml.grpc.interceptors.prometheus.TYPE_CHECKING",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_GRPC_كونتينت_TYPE": "bentoml.grpc.interceptors.opentelemetry.GRPC_CONTENT_TYPE",
    "بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_TYPE_تشيكينج": "bentoml.grpc.interceptors.opentelemetry.TYPE_CHECKING",
    "بنتو_سيرفير_STOP_مهلة": "bentoml.server.STOP_TIMEOUT",
    "بنتو_سيرفير_TYPE_تشيكينج": "bentoml.server.TYPE_CHECKING",
    "بنتو_سيرفير_بينتومل_SERVE_FROM_سيرفير_API": "bentoml.server.BENTOML_SERVE_FROM_SERVER_API",
    "بنتو_سيرفينج_API_سيرفير_NAME": "bentoml.serving.API_SERVER_NAME",
    "بنتو_سيرفينج_IS_WSL": "bentoml.serving.IS_WSL",
    "بنتو_سيرفينج_MAX_AF_UNIX_PATH_طول": "bentoml.serving.MAX_AF_UNIX_PATH_LENGTH",
    "بنتو_سيرفينج_بروميثيوس_سيرفير_NAME": "bentoml.serving.PROMETHEUS_SERVER_NAME",
    "بنتو_سيرفينج_بروميثيوس_ميساج": "bentoml.serving.PROMETHEUS_MESSAGE",
    "بنتو_سيرفينج_سكريبت_API_سيرفير": "bentoml.serving.SCRIPT_API_SERVER",
    "بنتو_سيرفينج_سكريبت_GRPC_API_سيرفير": "bentoml.serving.SCRIPT_GRPC_API_SERVER",
    "بنتو_سيرفينج_سكريبت_GRPC_بروميثيوس_سيرفير": "bentoml.serving.SCRIPT_GRPC_PROMETHEUS_SERVER",
    "بنتو_سيرفينج_سكريبت_رونير": "bentoml.serving.SCRIPT_RUNNER",
    "بنتو_سيرفينج_لاتيست_بروتوكول_فيرسيون": "bentoml.serving.LATEST_PROTOCOL_VERSION",
    "بنتو_ليجاسي_TYPE_تشيكينج": "bentoml.legacy.TYPE_CHECKING",
    "بنتو_موديلس_TYPE_تشيكينج": "bentoml.models.TYPE_CHECKING",
    "بنتو_يماجيس_TYPE_تشيكينج": "bentoml.images.TYPE_CHECKING",
}

IMPORT_MODULES = ['bentoml', 'bentoml.api_token', 'bentoml.bentos', 'bentoml.container', 'bentoml.deployment', 'bentoml.exceptions', 'bentoml.grpc.interceptors.access', 'bentoml.grpc.interceptors.opentelemetry', 'bentoml.grpc.interceptors.prometheus', 'bentoml.grpc.types', 'bentoml.grpc.utils', 'bentoml.grpc.v1.service_pb2', 'bentoml.grpc.v1alpha1.service_pb2', 'bentoml.images', 'bentoml.legacy', 'bentoml.models', 'bentoml.server', 'bentoml.serving', 'bentoml.start']
IMPORT_CHECK = r"(?<![\w.])(?:bentoml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BENTOML_HELP = [
    "# bentoml - نشر نماذج تعلم الآلة",
]

_BENTOML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bentoml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BENTOML_CONSTS:
        return BENTOML_CONSTS[word]
    if word in BENTOML_FUNCS:
        return BENTOML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BENTOML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BENTOML_TOKEN.sub(_bentoml_replace, text)
