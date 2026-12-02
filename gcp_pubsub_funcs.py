"""مولّد تلقائياً — مكتبة gcp_pubsub لـ APL.

الرسائل والنشر والاشتراك في جوجل.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google.cloud.pubsub_v1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCP_PUBSUB_FUNCS = {
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_AI_ينفيرينك": "google.cloud.pubsub_v1.types.AIInference",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_إعادة_محاولة_بوليسي": "google.cloud.pubsub_v1.types.RetryPolicy",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_إنشاء_سنابشوت_ريكويست": "google.cloud.pubsub_v1.types.CreateSnapshotRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ابحث_ريسبونس": "google.cloud.pubsub_v1.types.SeekResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ابحث_ريكويست": "google.cloud.pubsub_v1.types.SeekRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_احذف_توبيك_ريكويست": "google.cloud.pubsub_v1.types.DeleteTopicRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_احذف_سنابشوت_ريكويست": "google.cloud.pubsub_v1.types.DeleteSnapshotRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_احذف_سوبسكريبتيون_ريكويست": "google.cloud.pubsub_v1.types.DeleteSubscriptionRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_اكنوليدج_ريكويست": "google.cloud.pubsub_v1.types.AcknowledgeRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_باتش_سيتينجس": "google.cloud.pubsub_v1.types.BatchSettings",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بلاتفورم_لوجس_سيتينجس": "google.cloud.pubsub_v1.types.PlatformLogsSettings",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبسوب_كلينت_تيليميتري": "google.cloud.pubsub_v1.types.PubsubClientTelemetry",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبسوب_ميساج": "google.cloud.pubsub_v1.types.PubsubMessage",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبليش_ريسبونس": "google.cloud.pubsub_v1.types.PublishResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبليش_ريكويست": "google.cloud.pubsub_v1.types.PublishRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبليش_فلو_كونترول": "google.cloud.pubsub_v1.types.PublishFlowControl",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوبليشير_خيارات": "google.cloud.pubsub_v1.types.PublisherOptions",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بوش_إعداد": "google.cloud.pubsub_v1.types.PushConfig",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بول_ريسبونس": "google.cloud.pubsub_v1.types.PullResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بول_ريكويست": "google.cloud.pubsub_v1.types.PullRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بيج_كويري_إعداد": "google.cloud.pubsub_v1.types.BigQueryConfig",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_بيجتابل_إعداد": "google.cloud.pubsub_v1.types.BigtableConfig",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_توبيك": "google.cloud.pubsub_v1.types.Topic",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_جافا_سكريبت_UDF": "google.cloud.pubsub_v1.types.JavaScriptUDF",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_جلب_توبيك_ريكويست": "google.cloud.pubsub_v1.types.GetTopicRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_جلب_سنابشوت_ريكويست": "google.cloud.pubsub_v1.types.GetSnapshotRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_جلب_سوبسكريبتيون_ريكويست": "google.cloud.pubsub_v1.types.GetSubscriptionRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حد_يكسيديد_بيهافيور": "google.cloud.pubsub_v1.types.LimitExceededBehavior",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حدّث_توبيك_ريكويست": "google.cloud.pubsub_v1.types.UpdateTopicRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حدّث_سنابشوت_ريكويست": "google.cloud.pubsub_v1.types.UpdateSnapshotRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حدّث_سوبسكريبتيون_ريكويست": "google.cloud.pubsub_v1.types.UpdateSubscriptionRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ديتاتش_سوبسكريبتيون_ريسبونس": "google.cloud.pubsub_v1.types.DetachSubscriptionResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ديتاتش_سوبسكريبتيون_ريكويست": "google.cloud.pubsub_v1.types.DetachSubscriptionRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ديد_ليتير_بوليسي": "google.cloud.pubsub_v1.types.DeadLetterPolicy",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ريسيفيد_ميساج": "google.cloud.pubsub_v1.types.ReceivedMessage",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ستريمينج_بول_ريسبونس": "google.cloud.pubsub_v1.types.StreamingPullResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ستريمينج_بول_ريكويست": "google.cloud.pubsub_v1.types.StreamingPullRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ستشيما_سيتينجس": "google.cloud.pubsub_v1.types.SchemaSettings",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_سنابشوت": "google.cloud.pubsub_v1.types.Snapshot",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_سوبسكريبتيون": "google.cloud.pubsub_v1.types.Subscription",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_سوبسكريبير_خيارات": "google.cloud.pubsub_v1.types.SubscriberOptions",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_فلو_كونترول": "google.cloud.pubsub_v1.types.FlowControl",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيك_سنابشوتس_ريسبونس": "google.cloud.pubsub_v1.types.ListTopicSnapshotsResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيك_سنابشوتس_ريكويست": "google.cloud.pubsub_v1.types.ListTopicSnapshotsRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيك_سوبسكريبتيونس_ريسبونس": "google.cloud.pubsub_v1.types.ListTopicSubscriptionsResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيك_سوبسكريبتيونس_ريكويست": "google.cloud.pubsub_v1.types.ListTopicSubscriptionsRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيكس_ريسبونس": "google.cloud.pubsub_v1.types.ListTopicsResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_توبيكس_ريكويست": "google.cloud.pubsub_v1.types.ListTopicsRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_سنابشوتس_ريسبونس": "google.cloud.pubsub_v1.types.ListSnapshotsResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_سنابشوتس_ريكويست": "google.cloud.pubsub_v1.types.ListSnapshotsRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_سوبسكريبتيونس_ريسبونس": "google.cloud.pubsub_v1.types.ListSubscriptionsResponse",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_قائمة_سوبسكريبتيونس_ريكويست": "google.cloud.pubsub_v1.types.ListSubscriptionsRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_كلاود_ستوراج_إعداد": "google.cloud.pubsub_v1.types.CloudStorageConfig",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_كومبريسيون": "google.cloud.pubsub_v1.types.Compression",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_موديفي_اك_موعد_نهائي_ريكويست": "google.cloud.pubsub_v1.types.ModifyAckDeadlineRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_موديفي_بوش_إعداد_ريكويست": "google.cloud.pubsub_v1.types.ModifyPushConfigRequest",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ميساج_ترانسفورم": "google.cloud.pubsub_v1.types.MessageTransform",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ميساج_ستوراج_بوليسي": "google.cloud.pubsub_v1.types.MessageStoragePolicy",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_يكسبيراتيون_بوليسي": "google.cloud.pubsub_v1.types.ExpirationPolicy",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ينجيستيون_بيانات_ساورك_سيتينجس": "google.cloud.pubsub_v1.types.IngestionDataSourceSettings",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_ينجيستيون_فيلور_يفينت": "google.cloud.pubsub_v1.types.IngestionFailureEvent",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_بدء_إنشاء_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.start_create_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_بدء_بوبليشير_باتشينج_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.start_publisher_batching_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_بدء_بوبليشير_فلو_كونترول_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.start_publisher_flow_control_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_نهاية_إنشاء_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.end_create_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_نهاية_بوبليشير_باتشينج_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.end_publisher_batching_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_بوبليش_ميساج_غلاف_بوبليش_ميساج_غلاف_نهاية_بوبليشير_فلو_كونترول_سبان": "google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper.PublishMessageWrapper.end_publisher_flow_control_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_بدء_اك_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.start_ack_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_بدء_موداك_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.start_modack_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_بدء_ناك_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.start_nack_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_أضف_بروسيس_سبان_يفينت": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.add_process_span_event",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_أضف_سوبسكريب_سبان_يفينت": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.add_subscribe_span_event",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_بدء_بروسيس_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.start_process_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_بدء_سوبسكريب_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.start_subscribe_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_بدء_سوبسكريب_ستشيدولير_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.start_subscribe_scheduler_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_بدء_سوبسكريب_كونكورينسي_كونترول_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.start_subscribe_concurrency_control_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_ضبط_سوبسكريب_سبان_نتيجة": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.set_subscribe_span_result",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_نهاية_بروسيس_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.end_process_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_نهاية_سوبسكريب_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.end_subscribe_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_نهاية_سوبسكريب_ستشيدولير_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.end_subscribe_scheduler_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_سوبسكريب_وبينتيليميتري_سوبسكريب_افتح_تيليميتري_نهاية_سوبسكريب_كونكورينسي_كونترول_سبان": "google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry.SubscribeOpenTelemetry.end_subscribe_concurrency_control_span",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_كونتيكست_بروباجاتيون_افتح_تيليميتري_كونتيكست_جيتير": "google.cloud.pubsub_v1.open_telemetry.context_propagation.OpenTelemetryContextGetter",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_كونتيكست_بروباجاتيون_افتح_تيليميتري_كونتيكست_جيتير_جلب": "google.cloud.pubsub_v1.open_telemetry.context_propagation.OpenTelemetryContextGetter.get",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_كونتيكست_بروباجاتيون_افتح_تيليميتري_كونتيكست_جيتير_مفاتيح": "google.cloud.pubsub_v1.open_telemetry.context_propagation.OpenTelemetryContextGetter.keys",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_كونتيكست_بروباجاتيون_افتح_تيليميتري_كونتيكست_سيتير": "google.cloud.pubsub_v1.open_telemetry.context_propagation.OpenTelemetryContextSetter",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_افتح_تيليميتري_كونتيكست_بروباجاتيون_افتح_تيليميتري_كونتيكست_سيتير_ضبط": "google.cloud.pubsub_v1.open_telemetry.context_propagation.OpenTelemetryContextSetter.set",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فلو_كونترولير_فلو_كونترولير": "google.cloud.pubsub_v1.publisher.flow_controller.FlowController",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فلو_كونترولير_فلو_كونترولير_أضف": "google.cloud.pubsub_v1.publisher.flow_controller.FlowController.add",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فلو_كونترولير_فلو_كونترولير_ريليس": "google.cloud.pubsub_v1.publisher.flow_controller.FlowController.release",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فوتوريس_فوتور": "google.cloud.pubsub_v1.publisher.futures.Future",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فوتوريس_فوتور_أضف_دون_رد_نداء": "google.cloud.pubsub_v1.publisher.futures.Future.add_done_callback",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فوتوريس_فوتور_كانسيل": "google.cloud.pubsub_v1.publisher.futures.Future.cancel",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فوتوريس_فوتور_كانسيليد": "google.cloud.pubsub_v1.publisher.futures.Future.cancelled",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_فوتوريس_فوتور_نتيجة": "google.cloud.pubsub_v1.publisher.futures.Future.result",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت": "google.cloud.pubsub_v1.PublisherClient",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت": "google.cloud.pubsub_v1.publisher.client.Client",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت_إيقاف": "google.cloud.pubsub_v1.publisher.client.Client.stop",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت_بوبليش": "google.cloud.pubsub_v1.publisher.client.Client.publish",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت_ريسوم_بوبليش": "google.cloud.pubsub_v1.publisher.client.Client.resume_publish",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.pubsub_v1.publisher.client.Client.from_service_account_file",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_كلينت_كلينت_ينسور_كلينوب_اند_كوميت_تيمير_رونس": "google.cloud.pubsub_v1.publisher.client.Client.ensure_cleanup_and_commit_timer_runs",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_يكسيبتيونس_بوبليش_إلى_باوسيد_ورديرينج_مفتاح_استثناء": "google.cloud.pubsub_v1.publisher.exceptions.PublishToPausedOrderingKeyException",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_يكسيبتيونس_بوبليش_خطأ": "google.cloud.pubsub_v1.publisher.exceptions.PublishError",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_يكسيبتيونس_فلو_كونترول_حد_خطأ": "google.cloud.pubsub_v1.publisher.exceptions.FlowControlLimitError",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_بوبليشير_يكسيبتيونس_ميساج_تو_لارج_خطأ": "google.cloud.pubsub_v1.publisher.exceptions.MessageTooLargeError",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_ستشيما_سيرفيك_كلينت": "google.cloud.pubsub_v1.SchemaServiceClient",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ثريد_ستشيدولير": "google.cloud.pubsub_v1.subscriber.scheduler.ThreadScheduler",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ثريد_ستشيدولير_ستشيدول": "google.cloud.pubsub_v1.subscriber.scheduler.ThreadScheduler.schedule",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ثريد_ستشيدولير_شوتدون": "google.cloud.pubsub_v1.subscriber.scheduler.ThreadScheduler.shutdown",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ستشيدولير": "google.cloud.pubsub_v1.subscriber.scheduler.Scheduler",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ستشيدولير_ستشيدول": "google.cloud.pubsub_v1.subscriber.scheduler.Scheduler.schedule",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ستشيدولير_ستشيدولير_شوتدون": "google.cloud.pubsub_v1.subscriber.scheduler.Scheduler.shutdown",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_ستريمينج_بول_فوتور": "google.cloud.pubsub_v1.subscriber.futures.StreamingPullFuture",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_ستريمينج_بول_فوتور_كانسيل": "google.cloud.pubsub_v1.subscriber.futures.StreamingPullFuture.cancel",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_ستريمينج_بول_فوتور_كانسيليد": "google.cloud.pubsub_v1.subscriber.futures.StreamingPullFuture.cancelled",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_فوتور": "google.cloud.pubsub_v1.subscriber.futures.Future",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_فوتور_كانسيل": "google.cloud.pubsub_v1.subscriber.futures.Future.cancel",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_فوتور_كانسيليد": "google.cloud.pubsub_v1.subscriber.futures.Future.cancelled",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_فوتوريس_فوتور_نتيجة": "google.cloud.pubsub_v1.subscriber.futures.Future.result",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_كلينت": "google.cloud.pubsub_v1.SubscriberClient",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_كلينت_كلينت": "google.cloud.pubsub_v1.subscriber.client.Client",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_كلينت_كلينت_أغلق": "google.cloud.pubsub_v1.subscriber.client.Client.close",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_كلينت_كلينت_سوبسكريب": "google.cloud.pubsub_v1.subscriber.client.Client.subscribe",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_كلينت_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.pubsub_v1.subscriber.client.Client.from_service_account_file",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج": "google.cloud.pubsub_v1.subscriber.message.Message",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_أسقط": "google.cloud.pubsub_v1.subscriber.message.Message.drop",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_اك": "google.cloud.pubsub_v1.subscriber.message.Message.ack",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_اك_ويث_ريسبونس": "google.cloud.pubsub_v1.subscriber.message.Message.ack_with_response",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_موديفي_اك_موعد_نهائي": "google.cloud.pubsub_v1.subscriber.message.Message.modify_ack_deadline",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_موديفي_اك_موعد_نهائي_ويث_ريسبونس": "google.cloud.pubsub_v1.subscriber.message.Message.modify_ack_deadline_with_response",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_ناك": "google.cloud.pubsub_v1.subscriber.message.Message.nack",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_ميساج_ميساج_ناك_ويث_ريسبونس": "google.cloud.pubsub_v1.subscriber.message.Message.nack_with_response",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_يكسيبتيونس_اكنوليدج_خطأ": "google.cloud.pubsub_v1.subscriber.exceptions.AcknowledgeError",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_سوبسكريبير_يكسيبتيونس_اكنوليدج_ستاتوس": "google.cloud.pubsub_v1.subscriber.exceptions.AcknowledgeStatus",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_فوتوريس_فوتور": "google.cloud.pubsub_v1.futures.Future",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_فوتوريس_فوتور_رونينج": "google.cloud.pubsub_v1.futures.Future.running",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_فوتوريس_فوتور_ضبط_استثناء": "google.cloud.pubsub_v1.futures.Future.set_exception",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_فوتوريس_فوتور_ضبط_رونينج_ور_نوتيفي_كانسيل": "google.cloud.pubsub_v1.futures.Future.set_running_or_notify_cancel",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_فوتوريس_فوتور_ضبط_نتيجة": "google.cloud.pubsub_v1.futures.Future.set_result",
}

GCP_PUBSUB_CONSTS = {
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حد_يكسيديد_بيهافيور_BLOCK": "google.cloud.pubsub_v1.types.LimitExceededBehavior.BLOCK",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حد_يكسيديد_بيهافيور_ERROR": "google.cloud.pubsub_v1.types.LimitExceededBehavior.ERROR",
    "جوجل_بوب_سب_كلاود_بوبسوب_ف_1_أنواع_حد_يكسيديد_بيهافيور_يجنور": "google.cloud.pubsub_v1.types.LimitExceededBehavior.IGNORE",
}

IMPORT_MODULES = ['google.cloud.pubsub_v1', 'google.cloud.pubsub_v1.futures', 'google.cloud.pubsub_v1.open_telemetry.context_propagation', 'google.cloud.pubsub_v1.open_telemetry.publish_message_wrapper', 'google.cloud.pubsub_v1.open_telemetry.subscribe_opentelemetry', 'google.cloud.pubsub_v1.publisher.client', 'google.cloud.pubsub_v1.publisher.exceptions', 'google.cloud.pubsub_v1.publisher.flow_controller', 'google.cloud.pubsub_v1.publisher.futures', 'google.cloud.pubsub_v1.subscriber.client', 'google.cloud.pubsub_v1.subscriber.exceptions', 'google.cloud.pubsub_v1.subscriber.futures', 'google.cloud.pubsub_v1.subscriber.message', 'google.cloud.pubsub_v1.subscriber.scheduler', 'google.cloud.pubsub_v1.types']
IMPORT_CHECK = r"(?<![\w.])(?:google.cloud.pubsub_v1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCP_PUBSUB_HELP = [
    "# gcp_pubsub - الرسائل والنشر والاشتراك في جوجل",
]

_GCP_PUBSUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcp_pubsub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCP_PUBSUB_CONSTS:
        return GCP_PUBSUB_CONSTS[word]
    if word in GCP_PUBSUB_FUNCS:
        return GCP_PUBSUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCP_PUBSUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCP_PUBSUB_TOKEN.sub(_gcp_pubsub_replace, text)
