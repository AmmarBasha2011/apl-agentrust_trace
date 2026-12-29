Last updated: 2026-12-06

# مكتبة agentrust_trace للغة APL

مكتبة agentrust_trace للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentrust_trace`.

## التثبيت

```
عمار مكتبة تحميل agentrust_trace
```

أو من داخل مشروعك:

```apl
استورد agentrust_trace
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentrust_trace`، فلازم تكون متسطبة:

```
pip install agentrust-trace
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 62، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتروست_تراك_ادابتيرس_اجت_AGT_سيسيون_نتيجة` | `agentrust_trace.adapters.agt.AGTSessionResult` | دالة |
| `اجينتروست_تراك_ادابتيرس_اجت_تراك_AGT_ادابتير` | `agentrust_trace.adapters.agt.TraceAGTAdapter` | دالة |
| `اجينتروست_تراك_ادابتيرس_اجت_تراك_AGT_ادابتير_بويلد_تروست_ريكورد` | `agentrust_trace.adapters.agt.TraceAGTAdapter.build_trust_record` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير` | `agentrust_trace.adapters.sandbox.TraceSandboxAdapter` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_بوندل_هاش` | `agentrust_trace.adapters.sandbox.TraceSandboxAdapter.bundle_hash` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_بويلد_تروست_ريكورد` | `agentrust_trace.adapters.sandbox.TraceSandboxAdapter.build_trust_record` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_ترانسكريبت_هاش` | `agentrust_trace.adapters.sandbox.TraceSandboxAdapter.transcript_hash` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_سوفتوار_ميسوريمينت` | `agentrust_trace.adapters.sandbox.TraceSandboxAdapter.software_measurement` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_ساندبوكس_اتيستاتيون` | `agentrust_trace.adapters.sandbox.SandboxAttestation` | دالة |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_ساندبوكس_سيسيون_نتيجة` | `agentrust_trace.adapters.sandbox.SandboxSessionResult` | دالة |
| `اجينتروست_تراك_بروفينانك_بروفينانك_خطأ` | `agentrust_trace.provenance.ProvenanceError` | دالة |
| `اجينتروست_تراك_بروفينانك_بويلد_ريكورد` | `agentrust_trace.provenance.build_record` | دالة |
| `اجينتروست_تراك_بروفينانك_تشيك_تول_كاتالوج` | `agentrust_trace.provenance.check_tool_catalog` | دالة |
| `اجينتروست_تراك_بروفينانك_تول_كاتالوج_ميسماتش` | `agentrust_trace.provenance.ToolCatalogMismatch` | دالة |
| `اجينتروست_تراك_بروفينانك_تول_كاتالوج_هاش` | `agentrust_trace.provenance.tool_catalog_hash` | دالة |
| `اجينتروست_تراك_بروفينانك_سيجن_ريكورد` | `agentrust_trace.provenance.sign_record` | دالة |
| `اجينتروست_تراك_بروفينانك_فيريفي_ريكورد` | `agentrust_trace.provenance.verify_record` | دالة |
| `اجينتروست_تراك_ريفوكاتيون_بوندل_ديجيست` | `agentrust_trace.revocation.bundle_digest` | دالة |
| `اجينتروست_تراك_ريفوكاتيون_تشيك_بوندل` | `agentrust_trace.revocation.check_bundle` | دالة |
| `اجينتروست_تراك_ريفوكاتيون_ريفوكاتيون_تشيك` | `agentrust_trace.revocation.RevocationCheck` | دالة |
| `اجينتروست_تراك_ريفوكاتيون_فيريفيكاتيون_نتيجة` | `agentrust_trace.revocation.VerificationResult` | دالة |
| `اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_سوكسيسور_اوتكوم` | `agentrust_trace.successor_observation.SuccessorOutcome` | دالة |
| `اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_سوكسيسور_وبسيرفاتيون_خطأ` | `agentrust_trace.successor_observation.SuccessorObservationError` | دالة |
| `اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_يفالوات_سوكسيسور_وبسيرفاتيون` | `agentrust_trace.successor_observation.evaluate_successor_observation` | دالة |
| `اجينتروست_تراك_سيتاتيون_تشيك_سيتاتيونس` | `agentrust_trace.citation.check_citations` | دالة |
| `اجينتروست_تراك_سيتاتيون_سيتاتيون_تشيك` | `agentrust_trace.citation.CitationCheck` | دالة |
| `اجينتروست_تراك_سيجن_انتشور_بايتات` | `agentrust_trace.sign.anchor_bytes` | دالة |
| `اجينتروست_تراك_سيجن_جوك_ثومبرينت` | `agentrust_trace.sign.jwk_thumbprint` | دالة |
| `اجينتروست_تراك_سيجن_جينيرات_مفتاح` | `agentrust_trace.sign.generate_key` | دالة |
| `اجينتروست_تراك_سيجن_حمّل_سيجنينج_مفتاح` | `agentrust_trace.sign.load_signing_key` | دالة |
| `اجينتروست_تراك_سيجن_حمّل_مفتاح` | `agentrust_trace.sign.load_key` | دالة |
| `اجينتروست_تراك_سيجن_سيجن_ريكورد` | `agentrust_trace.sign.sign_record` | دالة |
| `اجينتروست_تراك_سيجن_فيريفي_ريكورد` | `agentrust_trace.sign.verify_record` | دالة |
| `اجينتروست_تراك_سيجن_مفتاح_إلى_جوك` | `agentrust_trace.sign.key_to_jwk` | دالة |
| `اجينتروست_تراك_سيجن_ونانتشورابل_قيمة` | `agentrust_trace.sign.UnanchorableValue` | دالة |
| `اجينتروست_تراك_فاليدات_تكرار_يرورس` | `agentrust_trace.validate.iter_errors` | دالة |
| `اجينتروست_تراك_فاليدات_فاليدات_جسون` | `agentrust_trace.validate.validate_json` | دالة |
| `اجينتروست_تراك_كونتينت_ماركينج_بويلد_اسيرتيون` | `agentrust_trace.content_marking.build_assertion` | دالة |
| `اجينتروست_تراك_كونتينت_ماركينج_ريكورد_ميسماتش` | `agentrust_trace.content_marking.RecordMismatch` | دالة |
| `اجينتروست_تراك_كونتينت_ماركينج_فيريفي_اسيرتيون` | `agentrust_trace.content_marking.verify_assertion` | دالة |
| `اجينتروست_تراك_كونتينت_ماركينج_كونتينت_ماركينج_خطأ` | `agentrust_trace.content_marking.ContentMarkingError` | دالة |
| `اجينتروست_تراك_موديلس_JWK` | `agentrust_trace.models.JWK` | دالة |
| `اجينتروست_تراك_موديلس_ابريسال` | `agentrust_trace.models.Appraisal` | دالة |
| `اجينتروست_تراك_موديلس_بوليسي_معلومات` | `agentrust_trace.models.PolicyInfo` | دالة |
| `اجينتروست_تراك_موديلس_بويلد_بروفينانك` | `agentrust_trace.models.BuildProvenance` | دالة |
| `اجينتروست_تراك_موديلس_تروست_ريكورد` | `agentrust_trace.models.TrustRecord` | دالة |
| `اجينتروست_تراك_موديلس_تول_ترانسكريبت` | `agentrust_trace.models.ToolTranscript` | دالة |
| `اجينتروست_تراك_موديلس_ديليجاتيون` | `agentrust_trace.models.Delegation` | دالة |
| `اجينتروست_تراك_موديلس_رونتيم_معلومات` | `agentrust_trace.models.RuntimeInfo` | دالة |
| `اجينتروست_تراك_موديلس_ري_يكسيكوتيون` | `agentrust_trace.models.ReExecution` | دالة |
| `اجينتروست_تراك_موديلس_ريبرودوسيبيليتي` | `agentrust_trace.models.Reproducibility` | دالة |
| `اجينتروست_تراك_موديلس_ريفيرينك` | `agentrust_trace.models.Reference` | دالة |
| `اجينتروست_تراك_موديلس_كلوسور_ينتري` | `agentrust_trace.models.ClosureEntry` | دالة |
| `اجينتروست_تراك_موديلس_كونفيرماتيون_مفتاح` | `agentrust_trace.models.ConfirmationKey` | دالة |
| `اجينتروست_تراك_موديلس_موديل_معلومات` | `agentrust_trace.models.ModelInfo` | دالة |
| `اجينتروست_تراك_موديلس_وريجين` | `agentrust_trace.models.Origin` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_اوثوريزاتيون_دينيد` | `agentrust_trace.intent_bridge.AuthorizationDenied` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_اوثوريزاتيون_ميسماتش` | `agentrust_trace.intent_bridge.AuthorizationMismatch` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_ديجيست_جكس` | `agentrust_trace.intent_bridge.digest_jcs` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_سيجن_بريدج` | `agentrust_trace.intent_bridge.sign_bridge` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_فيريفي_بريدج` | `agentrust_trace.intent_bridge.verify_bridge` | دالة |
| `اجينتروست_تراك_ينتينت_بريدج_ينتينت_بريدج_خطأ` | `agentrust_trace.intent_bridge.IntentBridgeError` | دالة |
| `اجينتروست_تراك_TRACE_بروفيل_V0_2` | `agentrust_trace.TRACE_PROFILE_V0_2` | ثابت |
| `اجينتروست_تراك_ادابتيرس_اجت_JCS_SAFE_ينتيجير` | `agentrust_trace.adapters.agt.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_ادابتيرس_اجت_TRACE_MIN_IAT` | `agentrust_trace.adapters.agt.TRACE_MIN_IAT` | ثابت |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_JCS_SAFE_ينتيجير` | `agentrust_trace.adapters.sandbox.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_ادابتيرس_ساندبوكس_TRACE_MIN_IAT` | `agentrust_trace.adapters.sandbox.TRACE_MIN_IAT` | ثابت |
| `اجينتروست_تراك_بروفينانك_JCS_SAFE_ينتيجير` | `agentrust_trace.provenance.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_بروفينانك_فورمات` | `agentrust_trace.provenance.FORMAT` | ثابت |
| `اجينتروست_تراك_بروفينانك_فورمات_V2` | `agentrust_trace.provenance.FORMAT_V2` | ثابت |
| `اجينتروست_تراك_ريفوكاتيون_TRACE_بروفيل_V0_2` | `agentrust_trace.revocation.TRACE_PROFILE_V0_2` | ثابت |
| `اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_JCS_SAFE_ينتيجير` | `agentrust_trace.successor_observation.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_سيجن_JCS_SAFE_ينتيجير` | `agentrust_trace.sign.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_سيجن_TRACE_بروفيل_V0_2` | `agentrust_trace.sign.TRACE_PROFILE_V0_2` | ثابت |
| `اجينتروست_تراك_سيجن_TYPE_تشيكينج` | `agentrust_trace.sign.TYPE_CHECKING` | ثابت |
| `اجينتروست_تراك_كونتينت_ماركينج_اسيرتيون_LABEL` | `agentrust_trace.content_marking.ASSERTION_LABEL` | ثابت |
| `اجينتروست_تراك_كونتينت_ماركينج_اسيرتيون_فيرسيون` | `agentrust_trace.content_marking.ASSERTION_VERSION` | ثابت |
| `اجينتروست_تراك_موديلس_JCS_SAFE_ينتيجير` | `agentrust_trace.models.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_ينتينت_بريدج_JCS_SAFE_ينتيجير` | `agentrust_trace.intent_bridge.JCS_SAFE_INTEGER` | ثابت |
| `اجينتروست_تراك_ينتينت_بريدج_PIC_بروفيل` | `agentrust_trace.intent_bridge.PIC_PROFILE` | ثابت |
| `اجينتروست_تراك_ينتينت_بريدج_بريدج_بروفيل` | `agentrust_trace.intent_bridge.BRIDGE_PROFILE` | ثابت |
