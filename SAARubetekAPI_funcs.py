"""مولّد تلقائياً — مكتبة SAARubetekAPI لـ APL.

مكتبة SAARubetekAPI للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية SAARubetekAPI، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAARUBETEKAPI_FUNCS = {
    "مكتبة_غلاف_SAA_روبيتيك_API": "SAARubetekAPI.wrapper.SAARubetekAPI",
    "مكتبة_غلاف_SAA_روبيتيك_API_أغلق": "SAARubetekAPI.wrapper.SAARubetekAPI.close",
    "مكتبة_غلاف_SAA_روبيتيك_API_إنشاء_ويب_رتك_فيوير": "SAARubetekAPI.wrapper.SAARubetekAPI.create_web_rtc_viewer",
    "مكتبة_غلاف_SAA_روبيتيك_API_افتراضي_هيديرس": "SAARubetekAPI.wrapper.SAARubetekAPI.default_headers",
    "مكتبة_غلاف_SAA_روبيتيك_API_اوثوريزاتيون": "SAARubetekAPI.wrapper.SAARubetekAPI.authorization",
    "مكتبة_غلاف_SAA_روبيتيك_API_اوثينتيكاتيون": "SAARubetekAPI.wrapper.SAARubetekAPI.authentication",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_اكسيس_توكين": "SAARubetekAPI.wrapper.SAARubetekAPI.get_access_token",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_ديفيسيس": "SAARubetekAPI.wrapper.SAARubetekAPI.get_devices",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_ديفيك": "SAARubetekAPI.wrapper.SAARubetekAPI.get_device",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_كاميرا": "SAARubetekAPI.wrapper.SAARubetekAPI.get_camera",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_كاميراس": "SAARubetekAPI.wrapper.SAARubetekAPI.get_cameras",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_هوميس": "SAARubetekAPI.wrapper.SAARubetekAPI.get_homes",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_وسير": "SAARubetekAPI.wrapper.SAARubetekAPI.get_user",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_ويبرتك_توكين": "SAARubetekAPI.wrapper.SAARubetekAPI.get_webrtc_token",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_ينتيركومس": "SAARubetekAPI.wrapper.SAARubetekAPI.get_intercoms",
    "مكتبة_غلاف_SAA_روبيتيك_API_جلب_يوت_اكسيس_توكين": "SAARubetekAPI.wrapper.SAARubetekAPI.get_iot_access_token",
    "مكتبة_غلاف_SAA_روبيتيك_API_جينيرات_ديفيك_ويد": "SAARubetekAPI.wrapper.SAARubetekAPI.generate_device_uid",
    "مكتبة_غلاف_SAA_روبيتيك_API_دور_افتح": "SAARubetekAPI.wrapper.SAARubetekAPI.door_open",
    "مكتبة_غلاف_SAA_روبيتيك_API_ريفريش_توكينس": "SAARubetekAPI.wrapper.SAARubetekAPI.refresh_tokens",
    "مكتبة_غلاف_SAA_روبيتيك_API_ساف_ريفريش_توكين": "SAARubetekAPI.wrapper.SAARubetekAPI.save_refresh_token",
    "مكتبة_غلاف_SAA_روبيتيك_API_سيند_ريكويست": "SAARubetekAPI.wrapper.SAARubetekAPI.send_request",
    "مكتبة_غلاف_SAA_روبيتيك_API_واتش_فيديو": "SAARubetekAPI.wrapper.SAARubetekAPI.watch_video",
    "مكتبة_لوجير_ساف_لوجير": "SAARubetekAPI.logger.SafeLogger",
    "مكتبة_لوجير_ساف_لوجير_خطأ": "SAARubetekAPI.logger.SafeLogger.error",
    "مكتبة_لوجير_ساف_لوجير_ديبوج": "SAARubetekAPI.logger.SafeLogger.debug",
    "مكتبة_لوجير_ساف_لوجير_ساف": "SAARubetekAPI.logger.SafeLogger.safe",
    "مكتبة_لوجير_ساف_لوجير_ماسك_سينسيتيف": "SAARubetekAPI.logger.SafeLogger.mask_sensitive",
    "مكتبة_لوجير_ساف_لوجير_معلومات": "SAARubetekAPI.logger.SafeLogger.info",
    "مكتبة_لوجير_ساف_لوجير_وارنينج": "SAARubetekAPI.logger.SafeLogger.warning",
    "مكتبة_موديلس_ديفيك": "SAARubetekAPI.models.Device",
    "مكتبة_موديلس_ديفيك_بارس_آخر_اكتيفيتي": "SAARubetekAPI.models.Device.parse_last_activity",
    "مكتبة_موديلس_ديفيك_بارس_باراميتيرس": "SAARubetekAPI.models.Device.parse_parameters",
    "مكتبة_موديلس_ديفيك_حالة": "SAARubetekAPI.models.DeviceState",
    "مكتبة_موديلس_كاميرا": "SAARubetekAPI.models.Camera",
    "مكتبة_موديلس_كاميرا_بارس_اسم": "SAARubetekAPI.models.Camera.parse_name",
    "مكتبة_موديلس_كاميرا_بارس_حالة": "SAARubetekAPI.models.Camera.parse_state",
    "مكتبة_موديلس_هاوس": "SAARubetekAPI.models.House",
    "مكتبة_موديلس_هاوس_بارس_لوكاتيون": "SAARubetekAPI.models.House.parse_location",
    "مكتبة_موديلس_وسير": "SAARubetekAPI.models.User",
    "مكتبة_موديلس_وسير_موديل_بوست_ينيت": "SAARubetekAPI.models.User.model_post_init",
    "مكتبة_موديلس_ينتيركوم": "SAARubetekAPI.models.Intercom",
    "مكتبة_موديلس_ينتيركوم_بارس_فيسيبل_اسم": "SAARubetekAPI.models.Intercom.parse_visible_name",
    "مكتبة_ويبرتك_بارس_يك": "SAARubetekAPI.webrtc.parse_ice",
    "مكتبة_ويبرتك_ربك": "SAARubetekAPI.webrtc.Rpc",
    "مكتبة_ويبرتك_ربك_أغلق": "SAARubetekAPI.webrtc.Rpc.close",
    "مكتبة_ويبرتك_ربك_افتح": "SAARubetekAPI.webrtc.Rpc.open",
    "مكتبة_ويبرتك_ربك_اوث": "SAARubetekAPI.webrtc.Rpc.auth",
    "مكتبة_ويبرتك_ربك_بينج": "SAARubetekAPI.webrtc.Rpc.ping",
    "مكتبة_ويبرتك_ربك_سدب_انسوير": "SAARubetekAPI.webrtc.Rpc.sdp_answer",
    "مكتبة_ويبرتك_ربك_يك": "SAARubetekAPI.webrtc.Rpc.ice",
    "مكتبة_ويبرتك_ويب_RTC_فيوير": "SAARubetekAPI.webrtc.WebRTCViewer",
    "مكتبة_ويبرتك_ويب_RTC_فيوير_أغلق": "SAARubetekAPI.webrtc.WebRTCViewer.close",
    "مكتبة_ويبرتك_ويب_RTC_فيوير_افتح": "SAARubetekAPI.webrtc.WebRTCViewer.open",
    "مكتبة_ويبرتك_ويب_RTC_فيوير_انتظار_ونتيل_افتح": "SAARubetekAPI.webrtc.WebRTCViewer.wait_until_open",
    "مكتبة_ويبرتك_ويب_RTC_فيوير_شغّل": "SAARubetekAPI.webrtc.WebRTCViewer.run",
    "مكتبة_يكسيبتيونس_D_دوس_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.DDosRubetekAPIError",
    "مكتبة_يكسيبتيونس_اوثوريزاتيون_ريكويريد_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.AuthorizationRequiredRubetekAPIError",
    "مكتبة_يكسيبتيونس_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.RubetekAPIError",
    "مكتبة_يكسيبتيونس_كلينت_كونيكتور_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.ClientConnectorRubetekAPIError",
    "مكتبة_يكسيبتيونس_مهلة_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.TimeoutRubetekAPIError",
    "مكتبة_يكسيبتيونس_وناوثوريزيد_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.UnauthorizedRubetekAPIError",
    "مكتبة_يكسيبتيونس_ونكنون_روبيتيك_API_خطأ": "SAARubetekAPI.exceptions.UnknownRubetekAPIError",
}

SAARUBETEKAPI_CONSTS = {
    "مكتبة_ويبرتك_OFFER_مهلة": "SAARubetekAPI.webrtc.OFFER_TIMEOUT",
    "مكتبة_ويبرتك_PING_ينتيرفال": "SAARubetekAPI.webrtc.PING_INTERVAL",
    "مكتبة_ويبرتك_WS_URL": "SAARubetekAPI.webrtc.WS_URL",
    "مكتبة_ويبرتك_تشانيل_ID": "SAARubetekAPI.webrtc.CHANNEL_ID",
    "مكتبة_ويبرتك_كاميرا_WS_URL": "SAARubetekAPI.webrtc.CAMERA_WS_URL",
    "مكتبة_ويبرتك_كاميرا_تشانيل_ID": "SAARubetekAPI.webrtc.CAMERA_CHANNEL_ID",
}

IMPORT_MODULES = ['SAARubetekAPI', 'SAARubetekAPI.exceptions', 'SAARubetekAPI.logger', 'SAARubetekAPI.models', 'SAARubetekAPI.webrtc', 'SAARubetekAPI.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:SAARubetekAPI)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAARUBETEKAPI_HELP = [
    "# SAARubetekAPI - مكتبة SAARubetekAPI للغة APL",
]

_SAARUBETEKAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _SAARubetekAPI_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAARUBETEKAPI_CONSTS:
        return SAARUBETEKAPI_CONSTS[word]
    if word in SAARUBETEKAPI_FUNCS:
        return SAARUBETEKAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAARUBETEKAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAARUBETEKAPI_TOKEN.sub(_SAARubetekAPI_replace, text)
