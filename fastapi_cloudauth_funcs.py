"""مولّد تلقائياً — مكتبة fastapi_cloudauth لـ APL.

مكتبة fastapi_cloudauth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_cloudauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_CLOUDAUTH_FUNCS = {
    "فاستابي_كلاوداوث_أساس_سكوبيد_اوث": "fastapi_cloudauth.base.ScopedAuth",
    "فاستابي_كلاوداوث_أساس_سكوبيد_اوث_استدعاء": "fastapi_cloudauth.base.ScopedAuth.call",
    "فاستابي_كلاوداوث_أساس_سكوبيد_اوث_سكوب": "fastapi_cloudauth.base.ScopedAuth.scope",
    "فاستابي_كلاوداوث_أساس_سكوبيد_اوث_كليم": "fastapi_cloudauth.base.ScopedAuth.claim",
    "فاستابي_كلاوداوث_أساس_كلاود_اوث": "fastapi_cloudauth.base.CloudAuth",
    "فاستابي_كلاوداوث_أساس_كلاود_اوث_استدعاء": "fastapi_cloudauth.base.CloudAuth.call",
    "فاستابي_كلاوداوث_أساس_كلاود_اوث_كلون": "fastapi_cloudauth.base.CloudAuth.clone",
    "فاستابي_كلاوداوث_أساس_وسير_معلومات_اوث": "fastapi_cloudauth.base.UserInfoAuth",
    "فاستابي_كلاوداوث_أساس_وسير_معلومات_اوث_استدعاء": "fastapi_cloudauth.base.UserInfoAuth.call",
    "فاستابي_كلاوداوث_أساس_وسير_معلومات_اوث_كليم": "fastapi_cloudauth.base.UserInfoAuth.claim",
    "فاستابي_كلاوداوث_اوث_0_JWKS": "fastapi_cloudauth.auth0.JWKS",
    "فاستابي_كلاوداوث_اوث_0_اوث_0": "fastapi_cloudauth.auth0.Auth0",
    "فاستابي_كلاوداوث_اوث_0_اوث_0_كليمس": "fastapi_cloudauth.auth0.Auth0Claims",
    "فاستابي_كلاوداوث_اوث_0_اوث_0_كورينت_وسير": "fastapi_cloudauth.auth0.Auth0CurrentUser",
    "فاستابي_كلاوداوث_اوث_0_اوث_0_يكسترا_فيريفير": "fastapi_cloudauth.auth0.Auth0ExtraVerifier",
    "فاستابي_كلاوداوث_اوث_0_جلب_يسوير": "fastapi_cloudauth.auth0.get_issuer",
    "فاستابي_كلاوداوث_فيريباس_JWKS": "fastapi_cloudauth.firebase.JWKS",
    "فاستابي_كلاوداوث_فيريباس_فيريباس_كليمس": "fastapi_cloudauth.firebase.FirebaseClaims",
    "فاستابي_كلاوداوث_فيريباس_فيريباس_كورينت_وسير": "fastapi_cloudauth.firebase.FirebaseCurrentUser",
    "فاستابي_كلاوداوث_فيريباس_فيريباس_يكسترا_فيريفير": "fastapi_cloudauth.firebase.FirebaseExtraVerifier",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JWKS": "fastapi_cloudauth.verification.JWKS",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JWKS_جلب_بوبليكي": "fastapi_cloudauth.verification.JWKS.get_publickey",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JWKS_ريفريش_مفاتيح": "fastapi_cloudauth.verification.JWKS.refresh_keys",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JWKS_نول": "fastapi_cloudauth.verification.JWKS.null",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JW_كس_فيريفير": "fastapi_cloudauth.verification.JWKsVerifier",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JW_كس_فيريفير_فيريفي_توكين": "fastapi_cloudauth.verification.JWKsVerifier.verify_token",
    "فاستابي_كلاوداوث_فيريفيكاتيون_JW_كس_فيريفير_كلون": "fastapi_cloudauth.verification.JWKsVerifier.clone",
    "فاستابي_كلاوداوث_فيريفيكاتيون_سكوبيد_JW_كس_فيريفير": "fastapi_cloudauth.verification.ScopedJWKsVerifier",
    "فاستابي_كلاوداوث_فيريفيكاتيون_سكوبيد_JW_كس_فيريفير_فيريفي_توكين": "fastapi_cloudauth.verification.ScopedJWKsVerifier.verify_token",
    "فاستابي_كلاوداوث_فيريفيكاتيون_سكوبيد_JW_كس_فيريفير_كلون": "fastapi_cloudauth.verification.ScopedJWKsVerifier.clone",
    "فاستابي_كلاوداوث_فيريفيكاتيون_فيريفير": "fastapi_cloudauth.verification.Verifier",
    "فاستابي_كلاوداوث_فيريفيكاتيون_فيريفير_فيريفي_توكين": "fastapi_cloudauth.verification.Verifier.verify_token",
    "فاستابي_كلاوداوث_فيريفيكاتيون_فيريفير_كلون": "fastapi_cloudauth.verification.Verifier.clone",
    "فاستابي_كلاوداوث_فيريفيكاتيون_وبيراتور": "fastapi_cloudauth.verification.Operator",
    "فاستابي_كلاوداوث_فيريفيكاتيون_يكسترا_فيريفير": "fastapi_cloudauth.verification.ExtraVerifier",
    "فاستابي_كلاوداوث_كوجنيتو_JWKS": "fastapi_cloudauth.cognito.JWKS",
    "فاستابي_كلاوداوث_كوجنيتو_كوجنيتو": "fastapi_cloudauth.cognito.Cognito",
    "فاستابي_كلاوداوث_كوجنيتو_كوجنيتو_كليمس": "fastapi_cloudauth.cognito.CognitoClaims",
    "فاستابي_كلاوداوث_كوجنيتو_كوجنيتو_كورينت_وسير": "fastapi_cloudauth.cognito.CognitoCurrentUser",
    "فاستابي_كلاوداوث_كوجنيتو_كوجنيتو_يكسترا_فيريفير": "fastapi_cloudauth.cognito.CognitoExtraVerifier",
}

FASTAPI_CLOUDAUTH_CONSTS = {
    "فاستابي_كلاوداوث_أساس_NOT_اوثينتيكاتيد": "fastapi_cloudauth.base.NOT_AUTHENTICATED",
    "فاستابي_كلاوداوث_أساس_NOT_فاليداتيد_كليمس": "fastapi_cloudauth.base.NOT_VALIDATED_CLAIMS",
    "فاستابي_كلاوداوث_اوث_0_NOT_فيريفيد": "fastapi_cloudauth.auth0.NOT_VERIFIED",
    "فاستابي_كلاوداوث_فيريباس_NOT_فيريفيد": "fastapi_cloudauth.firebase.NOT_VERIFIED",
    "فاستابي_كلاوداوث_فيريفيكاتيون_NOT_اوثينتيكاتيد": "fastapi_cloudauth.verification.NOT_AUTHENTICATED",
    "فاستابي_كلاوداوث_فيريفيكاتيون_NOT_فيريفيد": "fastapi_cloudauth.verification.NOT_VERIFIED",
    "فاستابي_كلاوداوث_فيريفيكاتيون_NO_بوبليكي": "fastapi_cloudauth.verification.NO_PUBLICKEY",
    "فاستابي_كلاوداوث_فيريفيكاتيون_SCOPE_NOT_ماتشيد": "fastapi_cloudauth.verification.SCOPE_NOT_MATCHED",
    "فاستابي_كلاوداوث_كوجنيتو_NOT_فيريفيد": "fastapi_cloudauth.cognito.NOT_VERIFIED",
    "فاستابي_كلاوداوث_ميساجيس_NOT_اوثينتيكاتيد": "fastapi_cloudauth.messages.NOT_AUTHENTICATED",
    "فاستابي_كلاوداوث_ميساجيس_NOT_فاليداتيد_كليمس": "fastapi_cloudauth.messages.NOT_VALIDATED_CLAIMS",
    "فاستابي_كلاوداوث_ميساجيس_NOT_فيريفيد": "fastapi_cloudauth.messages.NOT_VERIFIED",
    "فاستابي_كلاوداوث_ميساجيس_NO_بوبليكي": "fastapi_cloudauth.messages.NO_PUBLICKEY",
    "فاستابي_كلاوداوث_ميساجيس_SCOPE_NOT_ماتشيد": "fastapi_cloudauth.messages.SCOPE_NOT_MATCHED",
}

IMPORT_MODULES = ['fastapi_cloudauth', 'fastapi_cloudauth.auth0', 'fastapi_cloudauth.base', 'fastapi_cloudauth.cognito', 'fastapi_cloudauth.firebase', 'fastapi_cloudauth.messages', 'fastapi_cloudauth.verification']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_cloudauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_CLOUDAUTH_HELP = [
    "# fastapi_cloudauth - مكتبة fastapi_cloudauth للغة APL",
]

_FASTAPI_CLOUDAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_cloudauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_CLOUDAUTH_CONSTS:
        return FASTAPI_CLOUDAUTH_CONSTS[word]
    if word in FASTAPI_CLOUDAUTH_FUNCS:
        return FASTAPI_CLOUDAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_CLOUDAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_CLOUDAUTH_TOKEN.sub(_fastapi_cloudauth_replace, text)
