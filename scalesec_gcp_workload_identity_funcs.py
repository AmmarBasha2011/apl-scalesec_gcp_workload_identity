"""مولّد تلقائياً — مكتبة scalesec_gcp_workload_identity لـ APL.

مكتبة scalesec_gcp_workload_identity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scalesec_gcp_workload_identity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCALESEC_GCP_WORKLOAD_IDENTITY_FUNCS = {
    "سكيل_سيك_جي_سي_بي_مين_توكين_سيرفيك": "scalesec_gcp_workload_identity.main.TokenService",
    "سكيل_سيك_جي_سي_بي_مين_توكين_سيرفيك_جلب_توكين": "scalesec_gcp_workload_identity.main.TokenService.get_token",
    "سكيل_سيك_جي_سي_بي_نول_هاندلير": "scalesec_gcp_workload_identity.NullHandler",
    "سكيل_سيك_جي_سي_بي_نول_هاندلير_يميت": "scalesec_gcp_workload_identity.NullHandler.emit",
    "سكيل_سيك_جي_سي_بي_وتيلس_بيرير_اوث": "scalesec_gcp_workload_identity.utils.BearerAuth",
    "سكيل_سيك_جي_سي_بي_وتيلس_وتيلس": "scalesec_gcp_workload_identity.utils.Utils",
}

SCALESEC_GCP_WORKLOAD_IDENTITY_CONSTS = {
}

IMPORT_MODULES = ['scalesec_gcp_workload_identity', 'scalesec_gcp_workload_identity.main', 'scalesec_gcp_workload_identity.utils']
IMPORT_CHECK = r"(?<![\w.])(?:scalesec_gcp_workload_identity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCALESEC_GCP_WORKLOAD_IDENTITY_HELP = [
    "# scalesec_gcp_workload_identity - مكتبة scalesec_gcp_workload_identity للغة APL",
]

_SCALESEC_GCP_WORKLOAD_IDENTITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scalesec_gcp_workload_identity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCALESEC_GCP_WORKLOAD_IDENTITY_CONSTS:
        return SCALESEC_GCP_WORKLOAD_IDENTITY_CONSTS[word]
    if word in SCALESEC_GCP_WORKLOAD_IDENTITY_FUNCS:
        return SCALESEC_GCP_WORKLOAD_IDENTITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCALESEC_GCP_WORKLOAD_IDENTITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCALESEC_GCP_WORKLOAD_IDENTITY_TOKEN.sub(_scalesec_gcp_workload_identity_replace, text)
