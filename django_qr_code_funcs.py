"""مولّد تلقائياً — مكتبة django_qr_code لـ APL.

مكتبة qr_code للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qr_code، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_QR_CODE_FUNCS = {
    "قر_كود_ابس_قر_كود_إعداد": "qr_code.apps.QrCodeConfig",
    "قر_كود_قركود_وتيلس_QR_كود_خيارات": "qr_code.qrcode.utils.QRCodeOptions",
    "قر_كود_قركود_وتيلس_QR_كود_خيارات_كو_ساف": "qr_code.qrcode.utils.QRCodeOptions.kw_save",
    "قر_كود_قركود_وتيلس_QR_كود_خيارات_كو_ماك": "qr_code.qrcode.utils.QRCodeOptions.kw_make",
    "قر_كود_قركود_وتيلس_QR_كود_خيارات_كولور_مابينج": "qr_code.qrcode.utils.QRCodeOptions.color_mapping",
    "قر_كود_قركود_وتيلس_V_كارد": "qr_code.qrcode.utils.VCard",
    "قر_كود_قركود_وتيلس_V_كارد_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.VCard.make_qr_code_data",
    "قر_كود_قركود_وتيلس_V_يفينت": "qr_code.qrcode.utils.VEvent",
    "قر_كود_قركود_وتيلس_V_يفينت_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.VEvent.make_qr_code_data",
    "قر_كود_قركود_وتيلس_سويس_قر_بيل": "qr_code.qrcode.utils.SwissQrBill",
    "قر_كود_قركود_وتيلس_سويس_قر_بيل_ادريس": "qr_code.qrcode.utils.SwissQrBillAddress",
    "قر_كود_قركود_وتيلس_سويس_قر_بيل_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.SwissQrBill.make_qr_code_data",
    "قر_كود_قركود_وتيلس_كورديناتيس": "qr_code.qrcode.utils.Coordinates",
    "قر_كود_قركود_وتيلس_كورديناتيس_عشري_إلى_نص": "qr_code.qrcode.utils.Coordinates.float_to_str",
    "قر_كود_قركود_وتيلس_كورديناتيس_ماك_جوجل_مابس_نص": "qr_code.qrcode.utils.Coordinates.make_google_maps_text",
    "قر_كود_قركود_وتيلس_كورديناتيس_ماك_جيولوكاتيون_نص": "qr_code.qrcode.utils.Coordinates.make_geolocation_text",
    "قر_كود_قركود_وتيلس_كونتاكت_ديتيل": "qr_code.qrcode.utils.ContactDetail",
    "قر_كود_قركود_وتيلس_كونتاكت_ديتيل_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.ContactDetail.make_qr_code_data",
    "قر_كود_قركود_وتيلس_كونتاكت_ديتيل_يسكابيد_قيمة": "qr_code.qrcode.utils.ContactDetail.escaped_value",
    "قر_كود_قركود_وتيلس_ماك_تيل_نص": "qr_code.qrcode.utils.make_tel_text",
    "قر_كود_قركود_وتيلس_ماك_جوجل_بلي_نص": "qr_code.qrcode.utils.make_google_play_text",
    "قر_كود_قركود_وتيلس_ماك_سمس_نص": "qr_code.qrcode.utils.make_sms_text",
    "قر_كود_قركود_وتيلس_ماك_قر_ريفيرينك": "qr_code.qrcode.utils.make_qr_reference",
    "قر_كود_قركود_وتيلس_ماك_كريديتور_ريفيرينك": "qr_code.qrcode.utils.make_creditor_reference",
    "قر_كود_قركود_وتيلس_ماك_ياوتوب_نص": "qr_code.qrcode.utils.make_youtube_text",
    "قر_كود_قركود_وتيلس_مي_كارد": "qr_code.qrcode.utils.MeCard",
    "قر_كود_قركود_وتيلس_مي_كارد_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.MeCard.make_qr_code_data",
    "قر_كود_قركود_وتيلس_هل_قر_يبان": "qr_code.qrcode.utils.is_qr_iban",
    "قر_كود_قركود_وتيلس_ويفي_إعداد": "qr_code.qrcode.utils.WifiConfig",
    "قر_كود_قركود_وتيلس_ويفي_إعداد_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.WifiConfig.make_qr_code_data",
    "قر_كود_قركود_وتيلس_يبك_بيانات": "qr_code.qrcode.utils.EpcData",
    "قر_كود_قركود_وتيلس_يبك_بيانات_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.EpcData.make_qr_code_data",
    "قر_كود_قركود_وتيلس_يفينت_ترانسبارينسي": "qr_code.qrcode.utils.EventTransparency",
    "قر_كود_قركود_وتيلس_يفينت_ستاتوس": "qr_code.qrcode.utils.EventStatus",
    "قر_كود_قركود_وتيلس_يفينت_كلاس": "qr_code.qrcode.utils.EventClass",
    "قر_كود_قركود_وتيلس_يميل": "qr_code.qrcode.utils.Email",
    "قر_كود_قركود_وتيلس_يميل_ماك_قر_كود_بيانات": "qr_code.qrcode.utils.Email.make_qr_code_data",
}

DJANGO_QR_CODE_CONSTS = {
    "قر_كود_قركود_كونستانتس_TOKEN_طول": "qr_code.qrcode.constants.TOKEN_LENGTH",
    "قر_كود_قركود_كونستانتس_افتراضي_BOOST_ERROR": "qr_code.qrcode.constants.DEFAULT_BOOST_ERROR",
    "قر_كود_قركود_كونستانتس_افتراضي_CACHE_ينابليد": "qr_code.qrcode.constants.DEFAULT_CACHE_ENABLED",
    "قر_كود_قركود_كونستانتس_افتراضي_ECI": "qr_code.qrcode.constants.DEFAULT_ECI",
    "قر_كود_قركود_كونستانتس_افتراضي_ERROR_كوريكتيون": "qr_code.qrcode.constants.DEFAULT_ERROR_CORRECTION",
    "قر_كود_قركود_كونستانتس_افتراضي_IMAGE_فورمات": "qr_code.qrcode.constants.DEFAULT_IMAGE_FORMAT",
    "قر_كود_قركود_كونستانتس_افتراضي_URL_سيجناتور_ينابليد": "qr_code.qrcode.constants.DEFAULT_URL_SIGNATURE_ENABLED",
    "قر_كود_قركود_كونستانتس_افتراضي_بوردير_SIZE": "qr_code.qrcode.constants.DEFAULT_BORDER_SIZE",
    "قر_كود_قركود_كونستانتس_افتراضي_مودول_SIZE": "qr_code.qrcode.constants.DEFAULT_MODULE_SIZE",
    "قر_كود_قركود_كونستانتس_افتراضي_ينكودينج": "qr_code.qrcode.constants.DEFAULT_ENCODING",
    "قر_كود_قركود_كونستانتس_الوس_يكستيرنال_ريكويستس_FOR_ريجيستيريد_USER": "qr_code.qrcode.constants.ALLOWS_EXTERNAL_REQUESTS_FOR_REGISTERED_USER",
    "قر_كود_قركود_كونستانتس_سيجنينج_KEY": "qr_code.qrcode.constants.SIGNING_KEY",
    "قر_كود_قركود_كونستانتس_سيجنينج_SALT": "qr_code.qrcode.constants.SIGNING_SALT",
    "قر_كود_قركود_وتيلس_افتراضي_BOOST_ERROR": "qr_code.qrcode.utils.DEFAULT_BOOST_ERROR",
    "قر_كود_قركود_وتيلس_افتراضي_ECI": "qr_code.qrcode.utils.DEFAULT_ECI",
    "قر_كود_قركود_وتيلس_افتراضي_ERROR_كوريكتيون": "qr_code.qrcode.utils.DEFAULT_ERROR_CORRECTION",
    "قر_كود_قركود_وتيلس_افتراضي_IMAGE_فورمات": "qr_code.qrcode.utils.DEFAULT_IMAGE_FORMAT",
    "قر_كود_قركود_وتيلس_افتراضي_بوردير_SIZE": "qr_code.qrcode.utils.DEFAULT_BORDER_SIZE",
    "قر_كود_قركود_وتيلس_افتراضي_مودول_SIZE": "qr_code.qrcode.utils.DEFAULT_MODULE_SIZE",
    "قر_كود_قركود_وتيلس_افتراضي_ينكودينج": "qr_code.qrcode.utils.DEFAULT_ENCODING",
}

IMPORT_MODULES = ['qr_code', 'qr_code.apps', 'qr_code.qrcode.constants', 'qr_code.qrcode.utils']
IMPORT_CHECK = r"(?<![\w.])(?:qr_code)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_QR_CODE_HELP = [
    "# django_qr_code - مكتبة qr_code للغة APL",
]

_DJANGO_QR_CODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_qr_code_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_QR_CODE_CONSTS:
        return DJANGO_QR_CODE_CONSTS[word]
    if word in DJANGO_QR_CODE_FUNCS:
        return DJANGO_QR_CODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_QR_CODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_QR_CODE_TOKEN.sub(_django_qr_code_replace, text)
