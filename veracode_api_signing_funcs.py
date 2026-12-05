"""مولّد تلقائياً — مكتبة veracode_api_signing لـ APL.

مكتبة veracode_api_signing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية veracode_api_signing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERACODE_API_SIGNING_FUNCS = {
    "فيراكود_ابي_سيجنينج_بلوجين_ريكويستس_ريكويستس_اوث_بلوجين_فيراكود_HMAC": "veracode_api_signing.plugin_requests.RequestsAuthPluginVeracodeHMAC",
    "فيراكود_ابي_سيجنينج_بلوجين_ريكويستس_سيجن_ريكويست": "veracode_api_signing.plugin_requests.sign_request",
    "فيراكود_ابي_سيجنينج_بلوجين_هتبي_هتبي_بلوجين_فيراكود_هماك_اوث": "veracode_api_signing.plugin_httpie.HttpiePluginVeracodeHmacAuth",
    "فيراكود_ابي_سيجنينج_بلوجين_هتبي_هتبي_بلوجين_فيراكود_هماك_اوث_جلب_اوث": "veracode_api_signing.plugin_httpie.HttpiePluginVeracodeHmacAuth.get_auth",
    "فيراكود_ابي_سيجنينج_ريجيونس_احذف_بريفيكس_فروم_ابي_كريدينتيال": "veracode_api_signing.regions.remove_prefix_from_api_credential",
    "فيراكود_ابي_سيجنينج_ريجيونس_جلب_ريجيون_فور_ابي_كريدينتيال": "veracode_api_signing.regions.get_region_for_api_credential",
    "فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ابي_مفتاح_سيكريت": "veracode_api_signing.validation.validate_api_key_secret",
    "فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ابي_مفتاح_يد": "veracode_api_signing.validation.validate_api_key_id",
    "فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ستشيم": "veracode_api_signing.validation.validate_scheme",
    "فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_هيكس": "veracode_api_signing.validation.validate_hex",
    "فيراكود_ابي_سيجنينج_فورماتيرس_فورمات_سيجنينج_بيانات": "veracode_api_signing.formatters.format_signing_data",
    "فيراكود_ابي_سيجنينج_فورماتيرس_فورمات_فيراكود_هماك_هيدير": "veracode_api_signing.formatters.format_veracode_hmac_header",
    "فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_إنشاء_سيجناتور": "veracode_api_signing.veracode_hmac_auth.create_signature",
    "فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_إنشاء_هماك_شا_256_سيجناتور": "veracode_api_signing.veracode_hmac_auth.create_hmac_sha_256_signature",
    "فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_جينيرات_فيراكود_هماك_هيدير": "veracode_api_signing.veracode_hmac_auth.generate_veracode_hmac_header",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس": "veracode_api_signing.credentials.get_credentials",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_إعداد_ملف": "veracode_api_signing.credentials.get_credentials_from_config_file",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_فيليسيستيم": "veracode_api_signing.credentials.get_credentials_from_filesystem",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_ينفيرونمينت_فاريابليس": "veracode_api_signing.credentials.get_credentials_from_environment_variables",
    "فيراكود_ابي_سيجنينج_كلي_حمّل_كريدينتيالس_اند_جينيرات_هماك_هيدير": "veracode_api_signing.cli.load_credentials_and_generate_hmac_header",
    "فيراكود_ابي_سيجنينج_كلي_مين": "veracode_api_signing.cli.main",
    "فيراكود_ابي_سيجنينج_وتيلس_جلب_ستشيم_فروم_ورل": "veracode_api_signing.utils.get_scheme_from_url",
    "فيراكود_ابي_سيجنينج_وتيلس_جلب_كورينت_تيميستامب": "veracode_api_signing.utils.get_current_timestamp",
    "فيراكود_ابي_سيجنينج_وتيلس_جلب_مسار_اند_بارامس_فروم_ورل": "veracode_api_signing.utils.get_path_and_params_from_url",
    "فيراكود_ابي_سيجنينج_وتيلس_جلب_هوست_فروم_ورل": "veracode_api_signing.utils.get_host_from_url",
    "فيراكود_ابي_سيجنينج_وتيلس_جينيرات_نونك": "veracode_api_signing.utils.generate_nonce",
    "فيراكود_ابي_سيجنينج_يكسيبتيونس_فيراكود_API_سيجنينج_استثناء": "veracode_api_signing.exceptions.VeracodeAPISigningException",
    "فيراكود_ابي_سيجنينج_يكسيبتيونس_فيراكود_كريدينتيالس_خطأ": "veracode_api_signing.exceptions.VeracodeCredentialsError",
    "فيراكود_ابي_سيجنينج_يكسيبتيونس_ونسوبورتيد_اوث_ستشيم_استثناء": "veracode_api_signing.exceptions.UnsupportedAuthSchemeException",
}

VERACODE_API_SIGNING_CONSTS = {
    "فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_افتراضي_AUTH_ستشيم": "veracode_api_signing.veracode_hmac_auth.DEFAULT_AUTH_SCHEME",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_API_KEY_NAME": "veracode_api_signing.credentials.ENV_API_KEY_NAME",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_API_سيكريت_KEY_NAME": "veracode_api_signing.credentials.ENV_API_SECRET_KEY_NAME",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_بروفيل": "veracode_api_signing.credentials.ENV_PROFILE",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_FIX_ينستروكتيونس": "veracode_api_signing.credentials.FIX_INSTRUCTIONS",
    "فيراكود_ابي_سيجنينج_كريدينتيالس_بروفيل_افتراضي": "veracode_api_signing.credentials.PROFILE_DEFAULT",
}

IMPORT_MODULES = ['veracode_api_signing', 'veracode_api_signing.cli', 'veracode_api_signing.credentials', 'veracode_api_signing.exceptions', 'veracode_api_signing.formatters', 'veracode_api_signing.plugin_httpie', 'veracode_api_signing.plugin_requests', 'veracode_api_signing.regions', 'veracode_api_signing.utils', 'veracode_api_signing.validation', 'veracode_api_signing.veracode_hmac_auth']
IMPORT_CHECK = r"(?<![\w.])(?:veracode_api_signing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERACODE_API_SIGNING_HELP = [
    "# veracode_api_signing - مكتبة veracode_api_signing للغة APL",
]

_VERACODE_API_SIGNING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _veracode_api_signing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERACODE_API_SIGNING_CONSTS:
        return VERACODE_API_SIGNING_CONSTS[word]
    if word in VERACODE_API_SIGNING_FUNCS:
        return VERACODE_API_SIGNING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERACODE_API_SIGNING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERACODE_API_SIGNING_TOKEN.sub(_veracode_api_signing_replace, text)
