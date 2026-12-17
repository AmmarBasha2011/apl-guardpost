# مكتبة guardpost للغة APL

مكتبة guardpost للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `guardpost`.

## التثبيت

```
عمار مكتبة تحميل guardpost
```

أو من داخل مشروعك:

```apl
استورد guardpost
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `guardpost`، فلازم تكون متسطبة:

```
pip install guardpost
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 93، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جواردبوست_ابك_DI_نوت_كونفيجوريد_خطأ` | `guardpost.abc.DINotConfiguredError` | دالة |
| `جواردبوست_ابك_أساس_ستراتيجي` | `guardpost.abc.BaseStrategy` | دالة |
| `جواردبوست_ابك_ستراتيجي_كونفيجوراتيون_خطأ` | `guardpost.abc.StrategyConfigurationError` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_خطأ` | `guardpost.authorization.AuthorizationError` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي` | `guardpost.authorization.AuthorizationStrategy` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_أضف` | `guardpost.authorization.AuthorizationStrategy.add` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_اوثوريز` | `guardpost.authorization.AuthorizationStrategy.authorize` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_جلب_بوليسي` | `guardpost.authorization.AuthorizationStrategy.get_policy` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_ستراتيجي_ويث_افتراضي_بوليسي` | `guardpost.authorization.AuthorizationStrategy.with_default_policy` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست` | `guardpost.authorization.AuthorizationContext` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_امسح` | `guardpost.authorization.AuthorizationContext.clear` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_سوكسيد` | `guardpost.authorization.AuthorizationContext.succeed` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونتيكست_فيل` | `guardpost.authorization.AuthorizationContext.fail` | دالة |
| `جواردبوست_اوثوريزاتيون_اوثوريزاتيون_كونفيجوراتيون_خطأ` | `guardpost.authorization.AuthorizationConfigurationError` | دالة |
| `جواردبوست_اوثوريزاتيون_بوليسي` | `guardpost.authorization.Policy` | دالة |
| `جواردبوست_اوثوريزاتيون_بوليسي_أضف` | `guardpost.authorization.Policy.add` | دالة |
| `جواردبوست_اوثوريزاتيون_بوليسي_نوت_فاوند_خطأ` | `guardpost.authorization.PolicyNotFoundError` | دالة |
| `جواردبوست_اوثوريزاتيون_روليس_ريكويريمينت` | `guardpost.authorization.RolesRequirement` | دالة |
| `جواردبوست_اوثوريزاتيون_روليس_ريكويريمينت_هاندل` | `guardpost.authorization.RolesRequirement.handle` | دالة |
| `جواردبوست_اوثوريزاتيون_ريكويريمينت` | `guardpost.authorization.Requirement` | دالة |
| `جواردبوست_اوثوريزاتيون_ريكويريمينت_هاندل` | `guardpost.authorization.Requirement.handle` | دالة |
| `جواردبوست_اوثوريزاتيون_فوربيدين_خطأ` | `guardpost.authorization.ForbiddenError` | دالة |
| `جواردبوست_اوثوريزاتيون_وناوثوريزيد_خطأ` | `guardpost.authorization.UnauthorizedError` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي` | `guardpost.authentication.AuthenticationStrategy` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_أضف` | `guardpost.authentication.AuthenticationStrategy.add` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_اوثينتيكات` | `guardpost.authentication.AuthenticationStrategy.authenticate` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_ستشيميس_نوت_فاوند` | `guardpost.authentication.AuthenticationSchemesNotFound` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_هاندلير` | `guardpost.authentication.AuthenticationHandler` | دالة |
| `جواردبوست_اوثينتيكاتيون_اوثينتيكاتيون_هاندلير_اوثينتيكات` | `guardpost.authentication.AuthenticationHandler.authenticate` | دالة |
| `جواردبوست_اوثينتيكاتيون_وسير` | `guardpost.authentication.User` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي` | `guardpost.authentication.Identity` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي_جلب` | `guardpost.authentication.Identity.get` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي_هل_اوثينتيكاتيد` | `guardpost.authentication.Identity.is_authenticated` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_رول` | `guardpost.authentication.Identity.has_role` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_كليم` | `guardpost.authentication.Identity.has_claim` | دالة |
| `جواردبوست_اوثينتيكاتيون_يدينتيتي_يملك_كليم_قيمة` | `guardpost.authentication.Identity.has_claim_value` | دالة |
| `جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور` | `guardpost.protection.AuthenticationAttemptsStore` | دالة |
| `جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_امسح_محاولات` | `guardpost.protection.AuthenticationAttemptsStore.clear_attempts` | دالة |
| `جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات` | `guardpost.protection.AuthenticationAttemptsStore.get_failed_attempts` | دالة |
| `جواردبوست_بروتيكتيون_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات` | `guardpost.protection.AuthenticationAttemptsStore.set_failed_attempts` | دالة |
| `جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور` | `guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore` | دالة |
| `جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات` | `guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore.get_failed_attempts` | دالة |
| `جواردبوست_بروتيكتيون_سيلف_كلينينج_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات` | `guardpost.protection.SelfCleaningInMemoryAuthenticationAttemptsStore.set_failed_attempts` | دالة |
| `جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات` | `guardpost.protection.FailedAuthenticationAttempts` | دالة |
| `جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات_جلب_اج` | `guardpost.protection.FailedAuthenticationAttempts.get_age` | دالة |
| `جواردبوست_بروتيكتيون_فيليد_اوثينتيكاتيون_محاولات_ينكريس_كاونتير` | `guardpost.protection.FailedAuthenticationAttempts.increase_counter` | دالة |
| `جواردبوست_بروتيكتيون_معدل_ليميتير` | `guardpost.protection.RateLimiter` | دالة |
| `جواردبوست_بروتيكتيون_معدل_ليميتير_الو_اوثينتيكاتيون_محاولة` | `guardpost.protection.RateLimiter.allow_authentication_attempt` | دالة |
| `جواردبوست_بروتيكتيون_معدل_ليميتير_جلب_كونتيكست_مفتاح` | `guardpost.protection.RateLimiter.get_context_key` | دالة |
| `جواردبوست_بروتيكتيون_معدل_ليميتير_ستور_اوثينتيكاتيون_فيلور` | `guardpost.protection.RateLimiter.store_authentication_failure` | دالة |
| `جواردبوست_بروتيكتيون_معدل_ليميتير_فاليدات_اوثينتيكاتيون_محاولة` | `guardpost.protection.RateLimiter.validate_authentication_attempt` | دالة |
| `جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور` | `guardpost.protection.InMemoryAuthenticationAttemptsStore` | دالة |
| `جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_امسح_محاولات` | `guardpost.protection.InMemoryAuthenticationAttemptsStore.clear_attempts` | دالة |
| `جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_جلب_فيليد_محاولات` | `guardpost.protection.InMemoryAuthenticationAttemptsStore.get_failed_attempts` | دالة |
| `جواردبوست_بروتيكتيون_ين_ميموري_اوثينتيكاتيون_محاولات_ستور_ضبط_فيليد_محاولات` | `guardpost.protection.InMemoryAuthenticationAttemptsStore.set_failed_attempts` | دالة |
| `جواردبوست_جوكس_JWK` | `guardpost.jwks.JWK` | دالة |
| `جواردبوست_جوكس_JWKS` | `guardpost.jwks.JWKS` | دالة |
| `جواردبوست_جوكس_JWKS_حدّث` | `guardpost.jwks.JWKS.update` | دالة |
| `جواردبوست_جوكس_JWKS_فروم_قاموس` | `guardpost.jwks.JWKS.from_dict` | دالة |
| `جواردبوست_جوكس_JWK_فروم_قاموس` | `guardpost.jwks.JWK.from_dict` | دالة |
| `جواردبوست_جوكس_رسا_بيم_فروم_ن_اند_ي` | `guardpost.jwks.rsa_pem_from_n_and_e` | دالة |
| `جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير` | `guardpost.jwks.caching.CachingKeysProvider` | دالة |
| `جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير_جلب_مفاتيح` | `guardpost.jwks.caching.CachingKeysProvider.get_keys` | دالة |
| `جواردبوست_جوكس_كاتشينج_كاتشينج_مفاتيح_بروفيدير_جلب_مفتاح` | `guardpost.jwks.caching.CachingKeysProvider.get_key` | دالة |
| `جواردبوست_جوكس_مفاتيح_بروفيدير` | `guardpost.jwks.KeysProvider` | دالة |
| `جواردبوست_جوكس_مفاتيح_بروفيدير_جلب_مفاتيح` | `guardpost.jwks.KeysProvider.get_keys` | دالة |
| `جواردبوست_جوكس_مفتاح_نوع` | `guardpost.jwks.KeyType` | دالة |
| `جواردبوست_جوكس_مفتاح_نوع_فروم_نص` | `guardpost.jwks.KeyType.from_str` | دالة |
| `جواردبوست_جوكس_وبينيد_اقرأ_جوكس_فروم_اوثوريتي` | `guardpost.jwks.openid.read_jwks_from_authority` | دالة |
| `جواردبوست_جوكس_وبينيد_اقرأ_جوكس_فروم_اوثوريتي_اسينك` | `guardpost.jwks.openid.read_jwks_from_authority_async` | دالة |
| `جواردبوست_جوكس_وبينيد_اوثوريتي_مفاتيح_بروفيدير` | `guardpost.jwks.openid.AuthorityKeysProvider` | دالة |
| `جواردبوست_جوكس_وبينيد_اوثوريتي_مفاتيح_بروفيدير_جلب_مفاتيح` | `guardpost.jwks.openid.AuthorityKeysProvider.get_keys` | دالة |
| `جواردبوست_جوكس_ورلس_URL_مفاتيح_بروفيدير` | `guardpost.jwks.urls.URLKeysProvider` | دالة |
| `جواردبوست_جوكس_ورلس_URL_مفاتيح_بروفيدير_جلب_مفاتيح` | `guardpost.jwks.urls.URLKeysProvider.get_keys` | دالة |
| `جواردبوست_جوكس_ورلس_اقرأ_جوكس_فروم_ورل` | `guardpost.jwks.urls.read_jwks_from_url` | دالة |
| `جواردبوست_جوكس_ورلس_اقرأ_جوكس_فروم_ورل_اسينك` | `guardpost.jwks.urls.read_jwks_from_url_async` | دالة |
| `جواردبوست_جوكس_يك_بيم_فروم_كس_ي_كرف` | `guardpost.jwks.ec_pem_from_x_y_crv` | دالة |
| `جواردبوست_جوكس_ين_ميموري_مفاتيح_بروفيدير` | `guardpost.jwks.InMemoryKeysProvider` | دالة |
| `جواردبوست_جوكس_ين_ميموري_مفاتيح_بروفيدير_جلب_مفاتيح` | `guardpost.jwks.InMemoryKeysProvider.get_keys` | دالة |
| `جواردبوست_كومون_انونيماوس_بوليسي` | `guardpost.common.AnonymousPolicy` | دالة |
| `جواردبوست_كومون_انونيماوس_ريكويريمينت` | `guardpost.common.AnonymousRequirement` | دالة |
| `جواردبوست_كومون_انونيماوس_ريكويريمينت_هاندل` | `guardpost.common.AnonymousRequirement.handle` | دالة |
| `جواردبوست_كومون_اوثينتيكاتيد_ريكويريمينت` | `guardpost.common.AuthenticatedRequirement` | دالة |
| `جواردبوست_كومون_اوثينتيكاتيد_ريكويريمينت_هاندل` | `guardpost.common.AuthenticatedRequirement.handle` | دالة |
| `جواردبوست_كومون_كليمس_ريكويريمينت` | `guardpost.common.ClaimsRequirement` | دالة |
| `جواردبوست_كومون_كليمس_ريكويريمينت_هاندل` | `guardpost.common.ClaimsRequirement.handle` | دالة |
| `جواردبوست_وتيلس_اقرأ_جسون_بيانات` | `guardpost.utils.read_json_data` | دالة |
| `جواردبوست_وتيلس_جلب_رونينج_لوب` | `guardpost.utils.get_running_loop` | دالة |
| `جواردبوست_وتيلس_جلب_لوجير` | `guardpost.utils.get_logger` | دالة |
| `جواردبوست_يرورس_اوث_استثناء` | `guardpost.errors.AuthException` | دالة |
| `جواردبوست_يرورس_معدل_حد_يكسيديد_خطأ` | `guardpost.errors.RateLimitExceededError` | دالة |
| `جواردبوست_يرورس_ونسوبورتيد_فيتور_خطأ` | `guardpost.errors.UnsupportedFeatureError` | دالة |
| `جواردبوست_يرورس_ينفاليد_كريدينتيالس_خطأ` | `guardpost.errors.InvalidCredentialsError` | دالة |
