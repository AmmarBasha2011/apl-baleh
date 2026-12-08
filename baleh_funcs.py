"""مولّد تلقائياً — مكتبة baleh لـ APL.

مكتبة baleh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية baleh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BALEH_FUNCS = {
    "باليه_كلينت_بال_كلينت": "baleh.client.BaleClient",
    "باليه_كلينت_بال_كلينت_إيقاف_بولينج": "baleh.client.BaleClient.stop_polling",
    "باليه_كلينت_بال_كلينت_بدء_بولينج": "baleh.client.BaleClient.start_polling",
    "باليه_كلينت_بال_كلينت_جلب_تشات_ميمبير": "baleh.client.BaleClient.get_chat_member",
    "باليه_كلينت_بال_كلينت_جلب_وبداتيس": "baleh.client.BaleClient.get_updates",
    "باليه_كلينت_بال_كلينت_ديسكونيكت": "baleh.client.BaleClient.disconnect",
    "باليه_كلينت_بال_كلينت_ستشيدول_ميساج": "baleh.client.BaleClient.schedule_message",
    "باليه_كلينت_بال_كلينت_سيند_انيماتيون": "baleh.client.BaleClient.send_animation",
    "باليه_كلينت_بال_كلينت_سيند_اوديو": "baleh.client.BaleClient.send_audio",
    "باليه_كلينت_بال_كلينت_سيند_دوكومينت": "baleh.client.BaleClient.send_document",
    "باليه_كلينت_بال_كلينت_سيند_ستيكير": "baleh.client.BaleClient.send_sticker",
    "باليه_كلينت_بال_كلينت_سيند_فوتو": "baleh.client.BaleClient.send_photo",
    "باليه_كلينت_بال_كلينت_سيند_فويك": "baleh.client.BaleClient.send_voice",
    "باليه_كلينت_بال_كلينت_سيند_فيديو": "baleh.client.BaleClient.send_video",
    "باليه_كلينت_بال_كلينت_سيند_فيديو_نوت": "baleh.client.BaleClient.send_video_note",
    "باليه_كلينت_بال_كلينت_سيند_لوكاتيون": "baleh.client.BaleClient.send_location",
    "باليه_كلينت_بال_كلينت_سيند_ميساج": "baleh.client.BaleClient.send_message",
    "باليه_كلينت_بال_كلينت_عند_ميساج": "baleh.client.BaleClient.on_message",
    "باليه_كلينت_بال_كلينت_كونيكت": "baleh.client.BaleClient.connect",
    "باليه_وبجيكتس_تشات_تشات": "baleh.objects.chat.Chat",
    "باليه_وبجيكتس_ميساج_ميساج": "baleh.objects.message.Message",
    "باليه_وبجيكتس_ميساج_ميساج_ريبلي_نص": "baleh.objects.message.Message.reply_text",
    "باليه_وبجيكتس_وسير_وسير": "baleh.objects.user.User",
    "باليه_وتيلس_هيلبيرس_فورمات_ميساج": "baleh.utils.helpers.format_message",
    "باليه_وتيلس_هيلبيرس_هاندل_ريسبونس": "baleh.utils.helpers.handle_response",
}

BALEH_CONSTS = {
}

IMPORT_MODULES = ['baleh', 'baleh.client', 'baleh.objects.chat', 'baleh.objects.message', 'baleh.objects.user', 'baleh.utils.helpers']
IMPORT_CHECK = r"(?<![\w.])(?:baleh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BALEH_HELP = [
    "# baleh - مكتبة baleh للغة APL",
]

_BALEH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _baleh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BALEH_CONSTS:
        return BALEH_CONSTS[word]
    if word in BALEH_FUNCS:
        return BALEH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BALEH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BALEH_TOKEN.sub(_baleh_replace, text)
