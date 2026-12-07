"""مولّد تلقائياً — مكتبة certbot_dns_duckdns لـ APL.

مكتبة certbot_dns_duckdns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية certbot_dns_duckdns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CERTBOT_DNS_DUCKDNS_FUNCS = {
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_TXT_حدّث_خطأ": "certbot_dns_duckdns.duckdns.client.TXTUpdateError",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_دوك_DNS_كلينت": "certbot_dns_duckdns.duckdns.client.DuckDNSClient",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_دوك_DNS_كلينت_امسح_تكست_ريكورد": "certbot_dns_duckdns.duckdns.client.DuckDNSClient.clear_txt_record",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_دوك_DNS_كلينت_ضبط_تكست_ريكورد": "certbot_dns_duckdns.duckdns.client.DuckDNSClient.set_txt_record",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_نوت_فاليد_دوكدنس_توكين_خطأ": "certbot_dns_duckdns.duckdns.client.NotValidDuckdnsTokenError",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_نوت_فاليد_دوكدنس_دومين_خطأ": "certbot_dns_duckdns.duckdns.client.NotValidDuckdnsDomainError",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_هل_فاليد_دوكدنس_دومين": "certbot_dns_duckdns.duckdns.client.is_valid_duckdns_domain",
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_هل_فاليد_فول_دوكدنس_دومين": "certbot_dns_duckdns.duckdns.client.is_valid_full_duckdns_domain",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_اوثينتيكاتور": "certbot_dns_duckdns.cert.client.Authenticator",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_اوثينتيكاتور_أضف_بارسير_ارجومينتس": "certbot_dns_duckdns.cert.client.Authenticator.add_parser_arguments",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_اوثينتيكاتور_مور_معلومات": "certbot_dns_duckdns.cert.client.Authenticator.more_info",
}

CERTBOT_DNS_DUCKDNS_CONSTS = {
    "سيرتبوت_دنس_دوكدنس_دوكدنس_كلينت_BASE_URL": "certbot_dns_duckdns.duckdns.client.BASE_URL",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_ACME_تشالينج_TXT_بريفيكس": "certbot_dns_duckdns.cert.client.ACME_CHALLENGE_TXT_PREFIX",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_TOKEN_ENV_NAME": "certbot_dns_duckdns.cert.client.TOKEN_ENV_NAME",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_TXT_MAX_LEN": "certbot_dns_duckdns.cert.client.TXT_MAX_LEN",
    "سيرتبوت_دنس_دوكدنس_سيرت_كلينت_افتراضي_بروباجاتيون_ثوانٍ": "certbot_dns_duckdns.cert.client.DEFAULT_PROPAGATION_SECONDS",
}

IMPORT_MODULES = ['certbot_dns_duckdns', 'certbot_dns_duckdns.cert.client', 'certbot_dns_duckdns.duckdns.client']
IMPORT_CHECK = r"(?<![\w.])(?:certbot_dns_duckdns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CERTBOT_DNS_DUCKDNS_HELP = [
    "# certbot_dns_duckdns - مكتبة certbot_dns_duckdns للغة APL",
]

_CERTBOT_DNS_DUCKDNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _certbot_dns_duckdns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CERTBOT_DNS_DUCKDNS_CONSTS:
        return CERTBOT_DNS_DUCKDNS_CONSTS[word]
    if word in CERTBOT_DNS_DUCKDNS_FUNCS:
        return CERTBOT_DNS_DUCKDNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CERTBOT_DNS_DUCKDNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CERTBOT_DNS_DUCKDNS_TOKEN.sub(_certbot_dns_duckdns_replace, text)
