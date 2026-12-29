Last updated: 2026-12-02

# مكتبة bentoml للغة APL

نشر نماذج تعلم الآلة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bentoml`.

## التثبيت

```
عمار مكتبة تحميل bentoml
```

أو من داخل مشروعك:

```apl
استورد bentoml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bentoml`، فلازم تكون متسطبة:

```
pip install bentoml
```

## الكلمات اللي بتضيفها

**123 عنصراً عربياً** (الدوال: 90، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بنتو_ابي_توكين_إنشاء` | `bentoml.api_token.create` | دالة |
| `بنتو_ابي_توكين_احذف` | `bentoml.api_token.delete` | دالة |
| `بنتو_ابي_توكين_جلب` | `bentoml.api_token.get` | دالة |
| `بنتو_ابي_توكين_قائمة` | `bentoml.api_token.list` | دالة |
| `بنتو_بدء_بدء_جربك_سيرفير` | `bentoml.start.start_grpc_server` | دالة |
| `بنتو_بدء_بدء_رونير_سيرفير` | `bentoml.start.start_runner_server` | دالة |
| `بنتو_بدء_بدء_هتب_سيرفير` | `bentoml.start.start_http_server` | دالة |
| `بنتو_بينتوس_احذف` | `bentoml.bentos.delete` | دالة |
| `بنتو_بينتوس_بوش` | `bentoml.bentos.push` | دالة |
| `بنتو_بينتوس_بول` | `bentoml.bentos.pull` | دالة |
| `بنتو_بينتوس_بويلد` | `bentoml.bentos.build` | دالة |
| `بنتو_بينتوس_بويلد_بينتوفيل` | `bentoml.bentos.build_bentofile` | دالة |
| `بنتو_بينتوس_جلب` | `bentoml.bentos.get` | دالة |
| `بنتو_بينتوس_سيرف` | `bentoml.bentos.serve` | دالة |
| `بنتو_بينتوس_قائمة` | `bentoml.bentos.list` | دالة |
| `بنتو_بينتوس_كونتينيريز` | `bentoml.bentos.containerize` | دالة |
| `بنتو_بينتوس_يكسبورت_بينتو` | `bentoml.bentos.export_bento` | دالة |
| `بنتو_بينتوس_يمبورت_بينتو` | `bentoml.bentos.import_bento` | دالة |
| `بنتو_جربك_وتيلس_إلى_هتب_ستاتوس` | `bentoml.grpc.utils.to_http_status` | دالة |
| `بنتو_جربك_وتيلس_بارس_ميثود_اسم` | `bentoml.grpc.utils.parse_method_name` | دالة |
| `بنتو_جربك_وتيلس_جربك_ستاتوس_كود` | `bentoml.grpc.utils.grpc_status_code` | دالة |
| `بنتو_جربك_وتيلس_حمّل_فروم_ملف` | `bentoml.grpc.utils.load_from_file` | دالة |
| `بنتو_جربك_وتيلس_فاليدات_بروتو_فيلدس` | `bentoml.grpc.utils.validate_proto_fields` | دالة |
| `بنتو_جربك_وتيلس_ميثود_اسم` | `bentoml.grpc.utils.MethodName` | دالة |
| `بنتو_جربك_وتيلس_وراب_ربك_هاندلير` | `bentoml.grpc.utils.wrap_rpc_handler` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_اكسيس_اكسيس_سجل_سيرفير_ينتيرسيبتور` | `bentoml.grpc.interceptors.access.AccessLogServerInterceptor` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_اكسيس_اكسيس_سجل_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `bentoml.grpc.interceptors.access.AccessLogServerInterceptor.intercept_service` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_بروميثيوس_بروميثيوس_سيرفير_ينتيرسيبتور` | `bentoml.grpc.interceptors.prometheus.PrometheusServerInterceptor` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_بروميثيوس_بروميثيوس_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `bentoml.grpc.interceptors.prometheus.PrometheusServerInterceptor.intercept_service` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور` | `bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_بدء_سبان` | `bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.start_span` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ضبط_ريموت_كونتيكست` | `bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.set_remote_context` | دالة |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_اسينك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `bentoml.grpc.interceptors.opentelemetry.AsyncOpenTelemetryServerInterceptor.intercept_service` | دالة |
| `بنتو_ديبلويمينت_إنشاء` | `bentoml.deployment.create` | دالة |
| `بنتو_ديبلويمينت_ابلي` | `bentoml.deployment.apply` | دالة |
| `بنتو_ديبلويمينت_احذف` | `bentoml.deployment.delete` | دالة |
| `بنتو_ديبلويمينت_بدء` | `bentoml.deployment.start` | دالة |
| `بنتو_ديبلويمينت_تيرمينات` | `bentoml.deployment.terminate` | دالة |
| `بنتو_ديبلويمينت_جلب` | `bentoml.deployment.get` | دالة |
| `بنتو_ديبلويمينت_حدّث` | `bentoml.deployment.update` | دالة |
| `بنتو_ديبلويمينت_قائمة` | `bentoml.deployment.list` | دالة |
| `بنتو_سيرفير_HTTP_سيرفير` | `bentoml.server.HTTPServer` | دالة |
| `بنتو_سيرفير_HTTP_سيرفير_انتظار_ونتيل_ريدي` | `bentoml.server.HTTPServer.wait_until_ready` | دالة |
| `بنتو_سيرفير_HTTP_سيرفير_جلب_كلينت` | `bentoml.server.HTTPServer.get_client` | دالة |
| `بنتو_سيرفير_HTTP_سيرفير_كلينت` | `bentoml.server.HTTPServer.client` | دالة |
| `بنتو_سيرفير_جربك_سيرفير` | `bentoml.server.GrpcServer` | دالة |
| `بنتو_سيرفير_جربك_سيرفير_انتظار_ونتيل_ريدي` | `bentoml.server.GrpcServer.wait_until_ready` | دالة |
| `بنتو_سيرفير_سيرفير` | `bentoml.server.Server` | دالة |
| `بنتو_سيرفير_سيرفير_إيقاف` | `bentoml.server.Server.stop` | دالة |
| `بنتو_سيرفير_سيرفير_انتظار_ونتيل_ريدي` | `bentoml.server.Server.wait_until_ready` | دالة |
| `بنتو_سيرفير_سيرفير_بدء` | `bentoml.server.Server.start` | دالة |
| `بنتو_سيرفير_سيرفير_جلب_كلينت` | `bentoml.server.Server.get_client` | دالة |
| `بنتو_سيرفينج_إنشاء_واتشير` | `bentoml.serving.create_watcher` | دالة |
| `بنتو_سيرفينج_جد_تريتون_بيناري` | `bentoml.serving.find_triton_binary` | دالة |
| `بنتو_سيرفينج_سجل_جربكوي_ينستروكتيون` | `bentoml.serving.log_grpcui_instruction` | دالة |
| `بنتو_سيرفينج_سيرف_جربك_برودوكتيون` | `bentoml.serving.serve_grpc_production` | دالة |
| `بنتو_سيرفينج_سيرف_هتب_برودوكتيون` | `bentoml.serving.serve_http_production` | دالة |
| `بنتو_سيرفينج_سيرف_هتب_ديفيلوبمينت` | `bentoml.serving.serve_http_development` | دالة |
| `بنتو_سيرفينج_عند_سيرفيك_ديبلويمينت` | `bentoml.serving.on_service_deployment` | دالة |
| `بنتو_سيرفينج_كونستروكت_تيمياوتس_ارجس` | `bentoml.serving.construct_timeouts_args` | دالة |
| `بنتو_سيرفينج_كونستروكت_سل_ارجس` | `bentoml.serving.construct_ssl_args` | دالة |
| `بنتو_سيرفينج_ماك_ريلود_بلوجين` | `bentoml.serving.make_reload_plugin` | دالة |
| `بنتو_سيرفينج_ينسور_بروميثيوس_دير` | `bentoml.serving.ensure_prometheus_dir` | دالة |
| `بنتو_كونتينير_بويلد` | `bentoml.container.build` | دالة |
| `بنتو_كونتينير_جلب_كونتينيرفيل` | `bentoml.container.get_containerfile` | دالة |
| `بنتو_موديلس_إنشاء` | `bentoml.models.create` | دالة |
| `بنتو_موديلس_احذف` | `bentoml.models.delete` | دالة |
| `بنتو_موديلس_بوش` | `bentoml.models.push` | دالة |
| `بنتو_موديلس_بول` | `bentoml.models.pull` | دالة |
| `بنتو_موديلس_جلب` | `bentoml.models.get` | دالة |
| `بنتو_موديلس_قائمة` | `bentoml.models.list` | دالة |
| `بنتو_موديلس_يكسبورت_موديل` | `bentoml.models.export_model` | دالة |
| `بنتو_موديلس_يمبورت_موديل` | `bentoml.models.import_model` | دالة |
| `بنتو_يكسيبتيونس_API_ديبريكاتيد` | `bentoml.exceptions.APIDeprecated` | دالة |
| `بنتو_يكسيبتيونس_CLI_استثناء` | `bentoml.exceptions.CLIException` | دالة |
| `بنتو_يكسيبتيونس_باد_ينبوت` | `bentoml.exceptions.BadInput` | دالة |
| `بنتو_يكسيبتيونس_بينتو_ML_إعداد_استثناء` | `bentoml.exceptions.BentoMLConfigException` | دالة |
| `بنتو_يكسيبتيونس_بينتو_ML_استثناء` | `bentoml.exceptions.BentoMLException` | دالة |
| `بنتو_يكسيبتيونس_حالة_استثناء` | `bentoml.exceptions.StateException` | دالة |
| `بنتو_يكسيبتيونس_ريموت_استثناء` | `bentoml.exceptions.RemoteException` | دالة |
| `بنتو_يكسيبتيونس_سيرفير_حالة_استثناء` | `bentoml.exceptions.ServerStateException` | دالة |
| `بنتو_يكسيبتيونس_سيرفيك_ونافيلابل` | `bentoml.exceptions.ServiceUnavailable` | دالة |
| `بنتو_يكسيبتيونس_كلاود_REST_ابي_كلينت_خطأ` | `bentoml.exceptions.CloudRESTApiClientError` | دالة |
| `بنتو_يكسيبتيونس_ميسينج_ديبيندينسي_استثناء` | `bentoml.exceptions.MissingDependencyException` | دالة |
| `بنتو_يكسيبتيونس_نوت_فاوند` | `bentoml.exceptions.NotFound` | دالة |
| `بنتو_يكسيبتيونس_ونبروسيسابل_ينتيتي` | `bentoml.exceptions.UnprocessableEntity` | دالة |
| `بنتو_يكسيبتيونس_ونسيرفابل_استثناء` | `bentoml.exceptions.UnservableException` | دالة |
| `بنتو_يكسيبتيونس_يمبورت_سيرفيك_خطأ` | `bentoml.exceptions.ImportServiceError` | دالة |
| `بنتو_يكسيبتيونس_ينتيرنال_سيرفير_خطأ` | `bentoml.exceptions.InternalServerError` | دالة |
| `بنتو_يكسيبتيونس_ينفاليد_ارجومينت` | `bentoml.exceptions.InvalidArgument` | دالة |
| `بنتو_TYPE_تشيكينج` | `bentoml.TYPE_CHECKING` | ثابت |
| `بنتو_بدء_API_سيرفير` | `bentoml.start.API_SERVER` | ثابت |
| `بنتو_بدء_رونير` | `bentoml.start.RUNNER` | ثابت |
| `بنتو_بدء_سكريبت_API_سيرفير` | `bentoml.start.SCRIPT_API_SERVER` | ثابت |
| `بنتو_بدء_سكريبت_GRPC_API_سيرفير` | `bentoml.start.SCRIPT_GRPC_API_SERVER` | ثابت |
| `بنتو_بدء_سكريبت_GRPC_بروميثيوس_سيرفير` | `bentoml.start.SCRIPT_GRPC_PROMETHEUS_SERVER` | ثابت |
| `بنتو_بدء_سكريبت_رونير` | `bentoml.start.SCRIPT_RUNNER` | ثابت |
| `بنتو_بدء_لاتيست_بروتوكول_فيرسيون` | `bentoml.start.LATEST_PROTOCOL_VERSION` | ثابت |
| `بنتو_جربك_أنواع_TYPE_تشيكينج` | `bentoml.grpc.types.TYPE_CHECKING` | ثابت |
| `بنتو_جربك_وتيلس_GRPC_كونتينت_TYPE` | `bentoml.grpc.utils.GRPC_CONTENT_TYPE` | ثابت |
| `بنتو_جربك_وتيلس_TYPE_تشيكينج` | `bentoml.grpc.utils.TYPE_CHECKING` | ثابت |
| `بنتو_جربك_وتيلس_لاتيست_بروتوكول_فيرسيون` | `bentoml.grpc.utils.LATEST_PROTOCOL_VERSION` | ثابت |
| `بنتو_جربك_ينتيرسيبتورس_اكسيس_GRPC_كونتينت_TYPE` | `bentoml.grpc.interceptors.access.GRPC_CONTENT_TYPE` | ثابت |
| `بنتو_جربك_ينتيرسيبتورس_اكسيس_TYPE_تشيكينج` | `bentoml.grpc.interceptors.access.TYPE_CHECKING` | ثابت |
| `بنتو_جربك_ينتيرسيبتورس_بروميثيوس_TYPE_تشيكينج` | `bentoml.grpc.interceptors.prometheus.TYPE_CHECKING` | ثابت |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_GRPC_كونتينت_TYPE` | `bentoml.grpc.interceptors.opentelemetry.GRPC_CONTENT_TYPE` | ثابت |
| `بنتو_جربك_ينتيرسيبتورس_وبينتيليميتري_TYPE_تشيكينج` | `bentoml.grpc.interceptors.opentelemetry.TYPE_CHECKING` | ثابت |
| `بنتو_سيرفير_STOP_مهلة` | `bentoml.server.STOP_TIMEOUT` | ثابت |
| `بنتو_سيرفير_TYPE_تشيكينج` | `bentoml.server.TYPE_CHECKING` | ثابت |
| `بنتو_سيرفير_بينتومل_SERVE_FROM_سيرفير_API` | `bentoml.server.BENTOML_SERVE_FROM_SERVER_API` | ثابت |
| `بنتو_سيرفينج_API_سيرفير_NAME` | `bentoml.serving.API_SERVER_NAME` | ثابت |
| `بنتو_سيرفينج_IS_WSL` | `bentoml.serving.IS_WSL` | ثابت |
| `بنتو_سيرفينج_MAX_AF_UNIX_PATH_طول` | `bentoml.serving.MAX_AF_UNIX_PATH_LENGTH` | ثابت |
| `بنتو_سيرفينج_بروميثيوس_سيرفير_NAME` | `bentoml.serving.PROMETHEUS_SERVER_NAME` | ثابت |
| `بنتو_سيرفينج_بروميثيوس_ميساج` | `bentoml.serving.PROMETHEUS_MESSAGE` | ثابت |
| `بنتو_سيرفينج_سكريبت_API_سيرفير` | `bentoml.serving.SCRIPT_API_SERVER` | ثابت |
| `بنتو_سيرفينج_سكريبت_GRPC_API_سيرفير` | `bentoml.serving.SCRIPT_GRPC_API_SERVER` | ثابت |
| `بنتو_سيرفينج_سكريبت_GRPC_بروميثيوس_سيرفير` | `bentoml.serving.SCRIPT_GRPC_PROMETHEUS_SERVER` | ثابت |
| `بنتو_سيرفينج_سكريبت_رونير` | `bentoml.serving.SCRIPT_RUNNER` | ثابت |
| `بنتو_سيرفينج_لاتيست_بروتوكول_فيرسيون` | `bentoml.serving.LATEST_PROTOCOL_VERSION` | ثابت |
| `بنتو_ليجاسي_TYPE_تشيكينج` | `bentoml.legacy.TYPE_CHECKING` | ثابت |
| `بنتو_موديلس_TYPE_تشيكينج` | `bentoml.models.TYPE_CHECKING` | ثابت |
| `بنتو_يماجيس_TYPE_تشيكينج` | `bentoml.images.TYPE_CHECKING` | ثابت |
