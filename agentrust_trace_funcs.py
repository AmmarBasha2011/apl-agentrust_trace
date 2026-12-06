"""مولّد تلقائياً — مكتبة agentrust_trace لـ APL.

مكتبة agentrust_trace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentrust_trace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTRUST_TRACE_FUNCS = {
    "اجينتروست_تراك_ادابتيرس_اجت_AGT_سيسيون_نتيجة": "agentrust_trace.adapters.agt.AGTSessionResult",
    "اجينتروست_تراك_ادابتيرس_اجت_تراك_AGT_ادابتير": "agentrust_trace.adapters.agt.TraceAGTAdapter",
    "اجينتروست_تراك_ادابتيرس_اجت_تراك_AGT_ادابتير_بويلد_تروست_ريكورد": "agentrust_trace.adapters.agt.TraceAGTAdapter.build_trust_record",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير": "agentrust_trace.adapters.sandbox.TraceSandboxAdapter",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_بوندل_هاش": "agentrust_trace.adapters.sandbox.TraceSandboxAdapter.bundle_hash",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_بويلد_تروست_ريكورد": "agentrust_trace.adapters.sandbox.TraceSandboxAdapter.build_trust_record",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_ترانسكريبت_هاش": "agentrust_trace.adapters.sandbox.TraceSandboxAdapter.transcript_hash",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_تراك_ساندبوكس_ادابتير_سوفتوار_ميسوريمينت": "agentrust_trace.adapters.sandbox.TraceSandboxAdapter.software_measurement",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_ساندبوكس_اتيستاتيون": "agentrust_trace.adapters.sandbox.SandboxAttestation",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_ساندبوكس_سيسيون_نتيجة": "agentrust_trace.adapters.sandbox.SandboxSessionResult",
    "اجينتروست_تراك_بروفينانك_بروفينانك_خطأ": "agentrust_trace.provenance.ProvenanceError",
    "اجينتروست_تراك_بروفينانك_بويلد_ريكورد": "agentrust_trace.provenance.build_record",
    "اجينتروست_تراك_بروفينانك_تشيك_تول_كاتالوج": "agentrust_trace.provenance.check_tool_catalog",
    "اجينتروست_تراك_بروفينانك_تول_كاتالوج_ميسماتش": "agentrust_trace.provenance.ToolCatalogMismatch",
    "اجينتروست_تراك_بروفينانك_تول_كاتالوج_هاش": "agentrust_trace.provenance.tool_catalog_hash",
    "اجينتروست_تراك_بروفينانك_سيجن_ريكورد": "agentrust_trace.provenance.sign_record",
    "اجينتروست_تراك_بروفينانك_فيريفي_ريكورد": "agentrust_trace.provenance.verify_record",
    "اجينتروست_تراك_ريفوكاتيون_بوندل_ديجيست": "agentrust_trace.revocation.bundle_digest",
    "اجينتروست_تراك_ريفوكاتيون_تشيك_بوندل": "agentrust_trace.revocation.check_bundle",
    "اجينتروست_تراك_ريفوكاتيون_ريفوكاتيون_تشيك": "agentrust_trace.revocation.RevocationCheck",
    "اجينتروست_تراك_ريفوكاتيون_فيريفيكاتيون_نتيجة": "agentrust_trace.revocation.VerificationResult",
    "اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_سوكسيسور_اوتكوم": "agentrust_trace.successor_observation.SuccessorOutcome",
    "اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_سوكسيسور_وبسيرفاتيون_خطأ": "agentrust_trace.successor_observation.SuccessorObservationError",
    "اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_يفالوات_سوكسيسور_وبسيرفاتيون": "agentrust_trace.successor_observation.evaluate_successor_observation",
    "اجينتروست_تراك_سيتاتيون_تشيك_سيتاتيونس": "agentrust_trace.citation.check_citations",
    "اجينتروست_تراك_سيتاتيون_سيتاتيون_تشيك": "agentrust_trace.citation.CitationCheck",
    "اجينتروست_تراك_سيجن_انتشور_بايتات": "agentrust_trace.sign.anchor_bytes",
    "اجينتروست_تراك_سيجن_جوك_ثومبرينت": "agentrust_trace.sign.jwk_thumbprint",
    "اجينتروست_تراك_سيجن_جينيرات_مفتاح": "agentrust_trace.sign.generate_key",
    "اجينتروست_تراك_سيجن_حمّل_سيجنينج_مفتاح": "agentrust_trace.sign.load_signing_key",
    "اجينتروست_تراك_سيجن_حمّل_مفتاح": "agentrust_trace.sign.load_key",
    "اجينتروست_تراك_سيجن_سيجن_ريكورد": "agentrust_trace.sign.sign_record",
    "اجينتروست_تراك_سيجن_فيريفي_ريكورد": "agentrust_trace.sign.verify_record",
    "اجينتروست_تراك_سيجن_مفتاح_إلى_جوك": "agentrust_trace.sign.key_to_jwk",
    "اجينتروست_تراك_سيجن_ونانتشورابل_قيمة": "agentrust_trace.sign.UnanchorableValue",
    "اجينتروست_تراك_فاليدات_تكرار_يرورس": "agentrust_trace.validate.iter_errors",
    "اجينتروست_تراك_فاليدات_فاليدات_جسون": "agentrust_trace.validate.validate_json",
    "اجينتروست_تراك_كونتينت_ماركينج_بويلد_اسيرتيون": "agentrust_trace.content_marking.build_assertion",
    "اجينتروست_تراك_كونتينت_ماركينج_ريكورد_ميسماتش": "agentrust_trace.content_marking.RecordMismatch",
    "اجينتروست_تراك_كونتينت_ماركينج_فيريفي_اسيرتيون": "agentrust_trace.content_marking.verify_assertion",
    "اجينتروست_تراك_كونتينت_ماركينج_كونتينت_ماركينج_خطأ": "agentrust_trace.content_marking.ContentMarkingError",
    "اجينتروست_تراك_موديلس_JWK": "agentrust_trace.models.JWK",
    "اجينتروست_تراك_موديلس_ابريسال": "agentrust_trace.models.Appraisal",
    "اجينتروست_تراك_موديلس_بوليسي_معلومات": "agentrust_trace.models.PolicyInfo",
    "اجينتروست_تراك_موديلس_بويلد_بروفينانك": "agentrust_trace.models.BuildProvenance",
    "اجينتروست_تراك_موديلس_تروست_ريكورد": "agentrust_trace.models.TrustRecord",
    "اجينتروست_تراك_موديلس_تول_ترانسكريبت": "agentrust_trace.models.ToolTranscript",
    "اجينتروست_تراك_موديلس_ديليجاتيون": "agentrust_trace.models.Delegation",
    "اجينتروست_تراك_موديلس_رونتيم_معلومات": "agentrust_trace.models.RuntimeInfo",
    "اجينتروست_تراك_موديلس_ري_يكسيكوتيون": "agentrust_trace.models.ReExecution",
    "اجينتروست_تراك_موديلس_ريبرودوسيبيليتي": "agentrust_trace.models.Reproducibility",
    "اجينتروست_تراك_موديلس_ريفيرينك": "agentrust_trace.models.Reference",
    "اجينتروست_تراك_موديلس_كلوسور_ينتري": "agentrust_trace.models.ClosureEntry",
    "اجينتروست_تراك_موديلس_كونفيرماتيون_مفتاح": "agentrust_trace.models.ConfirmationKey",
    "اجينتروست_تراك_موديلس_موديل_معلومات": "agentrust_trace.models.ModelInfo",
    "اجينتروست_تراك_موديلس_وريجين": "agentrust_trace.models.Origin",
    "اجينتروست_تراك_ينتينت_بريدج_اوثوريزاتيون_دينيد": "agentrust_trace.intent_bridge.AuthorizationDenied",
    "اجينتروست_تراك_ينتينت_بريدج_اوثوريزاتيون_ميسماتش": "agentrust_trace.intent_bridge.AuthorizationMismatch",
    "اجينتروست_تراك_ينتينت_بريدج_ديجيست_جكس": "agentrust_trace.intent_bridge.digest_jcs",
    "اجينتروست_تراك_ينتينت_بريدج_سيجن_بريدج": "agentrust_trace.intent_bridge.sign_bridge",
    "اجينتروست_تراك_ينتينت_بريدج_فيريفي_بريدج": "agentrust_trace.intent_bridge.verify_bridge",
    "اجينتروست_تراك_ينتينت_بريدج_ينتينت_بريدج_خطأ": "agentrust_trace.intent_bridge.IntentBridgeError",
}

AGENTRUST_TRACE_CONSTS = {
    "اجينتروست_تراك_TRACE_بروفيل_V0_2": "agentrust_trace.TRACE_PROFILE_V0_2",
    "اجينتروست_تراك_ادابتيرس_اجت_JCS_SAFE_ينتيجير": "agentrust_trace.adapters.agt.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_ادابتيرس_اجت_TRACE_MIN_IAT": "agentrust_trace.adapters.agt.TRACE_MIN_IAT",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_JCS_SAFE_ينتيجير": "agentrust_trace.adapters.sandbox.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_ادابتيرس_ساندبوكس_TRACE_MIN_IAT": "agentrust_trace.adapters.sandbox.TRACE_MIN_IAT",
    "اجينتروست_تراك_بروفينانك_JCS_SAFE_ينتيجير": "agentrust_trace.provenance.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_بروفينانك_فورمات": "agentrust_trace.provenance.FORMAT",
    "اجينتروست_تراك_بروفينانك_فورمات_V2": "agentrust_trace.provenance.FORMAT_V2",
    "اجينتروست_تراك_ريفوكاتيون_TRACE_بروفيل_V0_2": "agentrust_trace.revocation.TRACE_PROFILE_V0_2",
    "اجينتروست_تراك_سوكسيسور_وبسيرفاتيون_JCS_SAFE_ينتيجير": "agentrust_trace.successor_observation.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_سيجن_JCS_SAFE_ينتيجير": "agentrust_trace.sign.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_سيجن_TRACE_بروفيل_V0_2": "agentrust_trace.sign.TRACE_PROFILE_V0_2",
    "اجينتروست_تراك_سيجن_TYPE_تشيكينج": "agentrust_trace.sign.TYPE_CHECKING",
    "اجينتروست_تراك_كونتينت_ماركينج_اسيرتيون_LABEL": "agentrust_trace.content_marking.ASSERTION_LABEL",
    "اجينتروست_تراك_كونتينت_ماركينج_اسيرتيون_فيرسيون": "agentrust_trace.content_marking.ASSERTION_VERSION",
    "اجينتروست_تراك_موديلس_JCS_SAFE_ينتيجير": "agentrust_trace.models.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_ينتينت_بريدج_JCS_SAFE_ينتيجير": "agentrust_trace.intent_bridge.JCS_SAFE_INTEGER",
    "اجينتروست_تراك_ينتينت_بريدج_PIC_بروفيل": "agentrust_trace.intent_bridge.PIC_PROFILE",
    "اجينتروست_تراك_ينتينت_بريدج_بريدج_بروفيل": "agentrust_trace.intent_bridge.BRIDGE_PROFILE",
}

IMPORT_MODULES = ['agentrust_trace', 'agentrust_trace.adapters.agt', 'agentrust_trace.adapters.sandbox', 'agentrust_trace.citation', 'agentrust_trace.content_marking', 'agentrust_trace.intent_bridge', 'agentrust_trace.models', 'agentrust_trace.provenance', 'agentrust_trace.revocation', 'agentrust_trace.sign', 'agentrust_trace.successor_observation', 'agentrust_trace.validate']
IMPORT_CHECK = r"(?<![\w.])(?:agentrust_trace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTRUST_TRACE_HELP = [
    "# agentrust_trace - مكتبة agentrust_trace للغة APL",
]

_AGENTRUST_TRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentrust_trace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTRUST_TRACE_CONSTS:
        return AGENTRUST_TRACE_CONSTS[word]
    if word in AGENTRUST_TRACE_FUNCS:
        return AGENTRUST_TRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTRUST_TRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTRUST_TRACE_TOKEN.sub(_agentrust_trace_replace, text)
