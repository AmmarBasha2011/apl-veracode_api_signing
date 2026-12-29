Last updated: 2026-12-05

# مكتبة veracode_api_signing للغة APL

مكتبة veracode_api_signing للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `veracode_api_signing`.

## التثبيت

```
عمار مكتبة تحميل veracode_api_signing
```

أو من داخل مشروعك:

```apl
استورد veracode_api_signing
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `veracode_api_signing`، فلازم تكون متسطبة:

```
pip install veracode-api-signing
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 29، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيراكود_ابي_سيجنينج_بلوجين_ريكويستس_ريكويستس_اوث_بلوجين_فيراكود_HMAC` | `veracode_api_signing.plugin_requests.RequestsAuthPluginVeracodeHMAC` | دالة |
| `فيراكود_ابي_سيجنينج_بلوجين_ريكويستس_سيجن_ريكويست` | `veracode_api_signing.plugin_requests.sign_request` | دالة |
| `فيراكود_ابي_سيجنينج_بلوجين_هتبي_هتبي_بلوجين_فيراكود_هماك_اوث` | `veracode_api_signing.plugin_httpie.HttpiePluginVeracodeHmacAuth` | دالة |
| `فيراكود_ابي_سيجنينج_بلوجين_هتبي_هتبي_بلوجين_فيراكود_هماك_اوث_جلب_اوث` | `veracode_api_signing.plugin_httpie.HttpiePluginVeracodeHmacAuth.get_auth` | دالة |
| `فيراكود_ابي_سيجنينج_ريجيونس_احذف_بريفيكس_فروم_ابي_كريدينتيال` | `veracode_api_signing.regions.remove_prefix_from_api_credential` | دالة |
| `فيراكود_ابي_سيجنينج_ريجيونس_جلب_ريجيون_فور_ابي_كريدينتيال` | `veracode_api_signing.regions.get_region_for_api_credential` | دالة |
| `فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ابي_مفتاح_سيكريت` | `veracode_api_signing.validation.validate_api_key_secret` | دالة |
| `فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ابي_مفتاح_يد` | `veracode_api_signing.validation.validate_api_key_id` | دالة |
| `فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_ستشيم` | `veracode_api_signing.validation.validate_scheme` | دالة |
| `فيراكود_ابي_سيجنينج_فاليداتيون_فاليدات_هيكس` | `veracode_api_signing.validation.validate_hex` | دالة |
| `فيراكود_ابي_سيجنينج_فورماتيرس_فورمات_سيجنينج_بيانات` | `veracode_api_signing.formatters.format_signing_data` | دالة |
| `فيراكود_ابي_سيجنينج_فورماتيرس_فورمات_فيراكود_هماك_هيدير` | `veracode_api_signing.formatters.format_veracode_hmac_header` | دالة |
| `فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_إنشاء_سيجناتور` | `veracode_api_signing.veracode_hmac_auth.create_signature` | دالة |
| `فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_إنشاء_هماك_شا_256_سيجناتور` | `veracode_api_signing.veracode_hmac_auth.create_hmac_sha_256_signature` | دالة |
| `فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_جينيرات_فيراكود_هماك_هيدير` | `veracode_api_signing.veracode_hmac_auth.generate_veracode_hmac_header` | دالة |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس` | `veracode_api_signing.credentials.get_credentials` | دالة |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_إعداد_ملف` | `veracode_api_signing.credentials.get_credentials_from_config_file` | دالة |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_فيليسيستيم` | `veracode_api_signing.credentials.get_credentials_from_filesystem` | دالة |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_جلب_كريدينتيالس_فروم_ينفيرونمينت_فاريابليس` | `veracode_api_signing.credentials.get_credentials_from_environment_variables` | دالة |
| `فيراكود_ابي_سيجنينج_كلي_حمّل_كريدينتيالس_اند_جينيرات_هماك_هيدير` | `veracode_api_signing.cli.load_credentials_and_generate_hmac_header` | دالة |
| `فيراكود_ابي_سيجنينج_كلي_مين` | `veracode_api_signing.cli.main` | دالة |
| `فيراكود_ابي_سيجنينج_وتيلس_جلب_ستشيم_فروم_ورل` | `veracode_api_signing.utils.get_scheme_from_url` | دالة |
| `فيراكود_ابي_سيجنينج_وتيلس_جلب_كورينت_تيميستامب` | `veracode_api_signing.utils.get_current_timestamp` | دالة |
| `فيراكود_ابي_سيجنينج_وتيلس_جلب_مسار_اند_بارامس_فروم_ورل` | `veracode_api_signing.utils.get_path_and_params_from_url` | دالة |
| `فيراكود_ابي_سيجنينج_وتيلس_جلب_هوست_فروم_ورل` | `veracode_api_signing.utils.get_host_from_url` | دالة |
| `فيراكود_ابي_سيجنينج_وتيلس_جينيرات_نونك` | `veracode_api_signing.utils.generate_nonce` | دالة |
| `فيراكود_ابي_سيجنينج_يكسيبتيونس_فيراكود_API_سيجنينج_استثناء` | `veracode_api_signing.exceptions.VeracodeAPISigningException` | دالة |
| `فيراكود_ابي_سيجنينج_يكسيبتيونس_فيراكود_كريدينتيالس_خطأ` | `veracode_api_signing.exceptions.VeracodeCredentialsError` | دالة |
| `فيراكود_ابي_سيجنينج_يكسيبتيونس_ونسوبورتيد_اوث_ستشيم_استثناء` | `veracode_api_signing.exceptions.UnsupportedAuthSchemeException` | دالة |
| `فيراكود_ابي_سيجنينج_فيراكود_هماك_اوث_افتراضي_AUTH_ستشيم` | `veracode_api_signing.veracode_hmac_auth.DEFAULT_AUTH_SCHEME` | ثابت |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_API_KEY_NAME` | `veracode_api_signing.credentials.ENV_API_KEY_NAME` | ثابت |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_API_سيكريت_KEY_NAME` | `veracode_api_signing.credentials.ENV_API_SECRET_KEY_NAME` | ثابت |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_ENV_بروفيل` | `veracode_api_signing.credentials.ENV_PROFILE` | ثابت |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_FIX_ينستروكتيونس` | `veracode_api_signing.credentials.FIX_INSTRUCTIONS` | ثابت |
| `فيراكود_ابي_سيجنينج_كريدينتيالس_بروفيل_افتراضي` | `veracode_api_signing.credentials.PROFILE_DEFAULT` | ثابت |
