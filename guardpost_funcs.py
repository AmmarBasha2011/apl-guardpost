"""مولّد تلقائياً — مكتبة guardpost لـ APL.

مكتبة guardpost للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية guardpost، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GUARDPOST_FUNCS = {
    "جواردبوست_ابك_DI_نوت_كونفيجوريد_خطأ": "guardpost.abc.DINotConfiguredError",
    "جواردبوست_ابك_أساس_ستراتيجي": "guardpost.abc.BaseStrategy",
    "جواردبوست_ابك_ستراتيجي_كونفيجوراتيون_خطأ": "guardpost.abc.StrategyConfigurationError",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_خطأ": "guardpost.authorization.AuthorizationError",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي": "guardpost.authorization.AuthorizationStrategy",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_أضف": "guardpost.authorization.AuthorizationStrategy.add",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_اوثوريز": "guardpost.authorization.AuthorizationStrategy.authorize",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_جلب_بوليسي": "guardpost.authorization.AuthorizationStrategy.get_policy",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_ويث_افتراضي_بوليسي": "guardpost.authorization.AuthorizationStrategy.with_default_policy",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست": "guardpost.authorization.AuthorizationContext",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_امسح": "guardpost.authorization.AuthorizationContext.clear",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_سوكسيد": "guardpost.authorization.AuthorizationContext.succeed",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_فيل": "guardpost.authorization.AuthorizationContext.fail",
    "جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونفيجوراتيون_خطأ": "guardpost.authorization.AuthorizationConfigurationError",
    "جواردبوست_اوثوريزاتيون_بوليسي": "guardpost.authorization.Policy",
    "جواردبوست_اوثوريزاتيون_بوليسي_أضف": "guardpost.authorization.Policy.add",
    "جواردبوست_اوثوريزاتيون_بوليسي_نوت_فاوند_خطأ": "guardpost.authorization.PolicyNotFoundError",
    "جواردبوست_اوثوريزاتيون_روليس_ريكويريمينت": "guardpost.authorization.RolesRequirement",
    "جواردبوست_اوثوريزاتيون_روليس_ريكويريمينت_هاندل": "guardpost.authorization.RolesRequirement.handle",
    "جواردبوست_اوثوريزاتيون_ريكويريمينت": "guardpost.authorization.Requirement",
    "جواردبوست_اوثوريزاتيون_ريكويريمينت_هاندل": "guardpost.authorization.Requirement.handle",
    "جواردبوست_اوثوريزاتيون_فوربيدين_خطأ": "guardpost.authorization.ForbiddenError",
    "جواردبوست_اوثوريزاتيون_وناوثوريزيد_خطأ": "guardpost.authorization.UnauthorizedError",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي": "guardpost.authentication.AuthenticationStrategy",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_أضف": "guardpost.authentication.AuthenticationStrategy.add",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_اوثينتيكات": "guardpost.authentication.AuthenticationStrategy.authenticate",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستشيميس_نوت_فاوند": "guardpost.authentication.AuthenticationSchemesNotFound",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_هاندلير": "guardpost.authentication.AuthenticationHandler",
    "جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_هاندلير_اوثينتيكات": "guardpost.authentication.AuthenticationHandler.authenticate",
    "جواردبوست_اوثينتيكاتيون_وسير": "guardpost.authentication.User",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي": "guardpost.authentication.Identity",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي_جلب": "guardpost.authentication.Identity.get",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي_هل_اوثينتيكاتيد": "guardpost.authentication.Identity.is_authenticated",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_رول": "guardpost.authentication.Identity.has_role",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_كليم": "guardpost.authentication.Identity.has_claim",
    "جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_كليم_قيمة": "guardpost.authentication.Identity.has_claim_value",
    "جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور": "guardpost.protection.AuthenticationAttemptsStore",
    "جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_امسح_محاولات": "guardpost.protection.AuthenticationAttemptsStore.clear_attempts",
    "جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات": "guardpost.protection.AuthenticationAttemptsStore.get_failed_attempts",
    "جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات": "guardpost.protection.AuthenticationAttemptsStore.set_failed_attempts",
    "جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور": "guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore",
    "جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات": "guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore.get_failed_attempts",
    "جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات": "guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore.set_failed_attempts",
    "جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات": "guardpost.protection.FailedAuthenticationAttempts",
    "جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات_جلب_اج": "guardpost.protection.FailedAuthenticationAttempts.get_age",
    "جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات_ينكريس_كاونتير": "guardpost.protection.FailedAuthenticationAttempts.increase_counter",
    "جواردبوست_بروتيكتيون_معدل_ليميتير": "guardpost.protection.RateLimiter",
    "جواردبوست_بروتيكتيون_معدل_ليميتير_الو_اوثينتيكاتيون_محاولة": "guardpost.protection.RateLimiter.allow_authentication_attempt",
    "جواردبوست_بروتيكتيون_معدل_ليميتير_جلب_كونتيكست_مفتاح": "guardpost.protection.RateLimiter.get_context_key",
    "جواردبوست_بروتيكتيون_معدل_ليميتير_ستور_اوثينتيكاتيون_فيلور": "guardpost.protection.RateLimiter.store_authentication_failure",
    "جواردبوست_بروتيكتيون_معدل_ليميتير_فاليدات_اوثينتيكاتيون_محاولة": "guardpost.protection.RateLimiter.validate_authentication_attempt",
    "جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور": "guardpost.protection.InMemoryAuthenticationAttemptsStore",
    "جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_امسح_محاولات": "guardpost.protection.InMemoryAuthenticationAttemptsStore.clear_attempts",
    "جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات": "guardpost.protection.InMemoryAuthenticationAttemptsStore.get_failed_attempts",
    "جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات": "guardpost.protection.InMemoryAuthenticationAttemptsStore.set_failed_attempts",
    "جواردبوست_جوكس_JWK": "guardpost.jwks.JWK",
    "جواردبوست_جوكس_JWKS": "guardpost.jwks.JWKS",
    "جواردبوست_جوكس_JWKS_حدّث": "guardpost.jwks.JWKS.update",
    "جواردبوست_جوكس_JWKS_فروم_قاموس": "guardpost.jwks.JWKS.from_dict",
    "جواردبوست_جوكس_JWK_فروم_قاموس": "guardpost.jwks.JWK.from_dict",
    "جواردبوست_جوكس_رسا_بيم_فروم_ن_اند_ي": "guardpost.jwks.rsa_pem_from_n_and_e",
    "جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير": "guardpost.jwks.caching.CachingKeysProvider",
    "جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير_جلب_مفاتيح": "guardpost.jwks.caching.CachingKeysProvider.get_keys",
    "جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير_جلب_مفتاح": "guardpost.jwks.caching.CachingKeysProvider.get_key",
    "جواردبوست_جوكس_مفاتيح_بروفيدير": "guardpost.jwks.KeysProvider",
    "جواردبوست_جوكس_مفاتيح_بروفيدير_جلب_مفاتيح": "guardpost.jwks.KeysProvider.get_keys",
    "جواردبوست_جوكس_مفتاح_نوع": "guardpost.jwks.KeyType",
    "جواردبوست_جوكس_مفتاح_نوع_فروم_نص": "guardpost.jwks.KeyType.from_str",
    "جواردبوست_جوكس_وبينيد_اقرأ_جوكس_فروم_اوثوريتي": "guardpost.jwks.openid.read_jwks_from_authority",
    "جواردبوست_جوكس_وبينيد_اقرأ_جوكس_فروم_اوثوريتي_اسينك": "guardpost.jwks.openid.read_jwks_from_authority_async",
    "جواردبوست_جوكس_وبينيد_اوثوريتي_مفاتيح_بروفيدير": "guardpost.jwks.openid.AuthorityKeysProvider",
    "جواردبوست_جوكس_وبينيد_اوثوريتي_مفاتيح_بروفيدير_جلب_مفاتيح": "guardpost.jwks.openid.AuthorityKeysProvider.get_keys",
    "جواردبوست_جوكس_ورلس_URL_مفاتيح_بروفيدير": "guardpost.jwks.urls.URLKeysProvider",
    "جواردبوست_جوكس_ورلس_URL_مفاتيح_بروفيدير_جلب_مفاتيح": "guardpost.jwks.urls.URLKeysProvider.get_keys",
    "جواردبوست_جوكس_ورلس_اقرأ_جوكس_فروم_ورل": "guardpost.jwks.urls.read_jwks_from_url",
    "جواردبوست_جوكس_ورلس_اقرأ_جوكس_فروم_ورل_اسينك": "guardpost.jwks.urls.read_jwks_from_url_async",
    "جواردبوست_جوكس_يك_بيم_فروم_كس_ي_كرف": "guardpost.jwks.ec_pem_from_x_y_crv",
    "جواردبوست_جوكس_ين_ميموري_مفاتيح_بروفيدير": "guardpost.jwks.InMemoryKeysProvider",
    "جواردبوست_جوكس_ين_ميموري_مفاتيح_بروفيدير_جلب_مفاتيح": "guardpost.jwks.InMemoryKeysProvider.get_keys",
    "جواردبوست_كومون_انونيماوس_بوليسي": "guardpost.common.AnonymousPolicy",
    "جواردبوست_كومون_انونيماوس_ريكويريمينت": "guardpost.common.AnonymousRequirement",
    "جواردبوست_كومون_انونيماوس_ريكويريمينت_هاندل": "guardpost.common.AnonymousRequirement.handle",
    "جواردبوست_كومون_اوثينتيكاتيد_ريكويريمينت": "guardpost.common.AuthenticatedRequirement",
    "جواردبوست_كومون_اوثينتيكاتيد_ريكويريمينت_هاندل": "guardpost.common.AuthenticatedRequirement.handle",
    "جواردبوست_كومون_كليمس_ريكويريمينت": "guardpost.common.ClaimsRequirement",
    "جواردبوست_كومون_كليمس_ريكويريمينت_هاندل": "guardpost.common.ClaimsRequirement.handle",
    "جواردبوست_وتيلس_اقرأ_جسون_بيانات": "guardpost.utils.read_json_data",
    "جواردبوست_وتيلس_جلب_رونينج_لوب": "guardpost.utils.get_running_loop",
    "جواردبوست_وتيلس_جلب_لوجير": "guardpost.utils.get_logger",
    "جواردبوست_يرورس_اوث_استثناء": "guardpost.errors.AuthException",
    "جواردبوست_يرورس_معدل_حد_يكسيديد_خطأ": "guardpost.errors.RateLimitExceededError",
    "جواردبوست_يرورس_ونسوبورتيد_فيتور_خطأ": "guardpost.errors.UnsupportedFeatureError",
    "جواردبوست_يرورس_ينفاليد_كريدينتيالس_خطأ": "guardpost.errors.InvalidCredentialsError",
}

GUARDPOST_CONSTS = {
}

IMPORT_MODULES = ['guardpost', 'guardpost.abc', 'guardpost.authentication', 'guardpost.authorization', 'guardpost.common', 'guardpost.errors', 'guardpost.jwks', 'guardpost.jwks.caching', 'guardpost.jwks.openid', 'guardpost.jwks.urls', 'guardpost.protection', 'guardpost.utils']
IMPORT_CHECK = r"(?<![\w.])(?:guardpost)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GUARDPOST_HELP = [
    "# guardpost - مكتبة guardpost للغة APL",
]

_GUARDPOST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _guardpost_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GUARDPOST_CONSTS:
        return GUARDPOST_CONSTS[word]
    if word in GUARDPOST_FUNCS:
        return GUARDPOST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GUARDPOST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GUARDPOST_TOKEN.sub(_guardpost_replace, text)
