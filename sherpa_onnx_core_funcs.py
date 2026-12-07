"""مولّد تلقائياً — مكتبة sherpa_onnx_core لـ APL.

مكتبة sherpa_onnx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sherpa_onnx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHERPA_ONNX_CORE_FUNCS = {
    "شيربا_ونكس_ديسبلي_امسح_كونسول": "sherpa_onnx.display.clear_console",
    "شيربا_ونكس_ديسبلي_جلب_كورينت_وقت": "sherpa_onnx.display.get_current_time",
    "شيربا_ونكس_ديسبلي_ديسبلي": "sherpa_onnx.display.Display",
    "شيربا_ونكس_ديسبلي_ديسبلي_حدّث_نص": "sherpa_onnx.display.Display.update_text",
    "شيربا_ونكس_ديسبلي_ديسبلي_ديسبلي": "sherpa_onnx.display.Display.display",
    "شيربا_ونكس_ديسبلي_ديسبلي_فيناليز_كورينت_سينتينك": "sherpa_onnx.display.Display.finalize_current_sentence",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير": "sherpa_onnx.keyword_spotter.KeywordSpotter",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_إنشاء_تدفق": "sherpa_onnx.keyword_spotter.KeywordSpotter.create_stream",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_توكينس": "sherpa_onnx.keyword_spotter.KeywordSpotter.tokens",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_تيميستامبس": "sherpa_onnx.keyword_spotter.KeywordSpotter.timestamps",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_جلب_نتيجة": "sherpa_onnx.keyword_spotter.KeywordSpotter.get_result",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ديكود_تدفق": "sherpa_onnx.keyword_spotter.KeywordSpotter.decode_stream",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ديكود_ستريمس": "sherpa_onnx.keyword_spotter.KeywordSpotter.decode_streams",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ريسيت_تدفق": "sherpa_onnx.keyword_spotter.KeywordSpotter.reset_stream",
    "شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_هل_ريدي": "sherpa_onnx.keyword_spotter.KeywordSpotter.is_ready",
    "شيربا_ونكس_وتيلس_نص_2_توكين": "sherpa_onnx.utils.text2token",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير": "sherpa_onnx.offline_recognizer.OfflineRecognizer",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_إنشاء_تدفق": "sherpa_onnx.offline_recognizer.OfflineRecognizer.create_stream",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_ديكود_تدفق": "sherpa_onnx.offline_recognizer.OfflineRecognizer.decode_stream",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_ديكود_ستريمس": "sherpa_onnx.offline_recognizer.OfflineRecognizer.decode_streams",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_بارافورمير": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_paraformer",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_تدن_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_tdnn_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ترانسدوسير": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_transducer",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_تيليسبيتش_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_telespeech_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_دولفين_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_dolphin_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_زيبفورمير_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_zipformer_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_سينس_فويك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_sense_voice",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فوناسر_نانو": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_funasr_nano",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فير_ريد_اسر": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_fire_red_asr",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فير_ريد_اسر_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_fire_red_asr_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_قوين_3_اسر": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_qwen3_asr",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_كوهير_ترانسكريب": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_cohere_transcribe",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_مونشين": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_moonshine",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_مونشين_ف_2": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_moonshine_v2",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ميداسر_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_medasr_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_نيمو_كاناري": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_nemo_canary",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_نيمو_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_nemo_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ومنيلينجوال_اسر_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_omnilingual_asr_ctc",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_وهيسبير": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_whisper",
    "شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_وينيت_كتك": "sherpa_onnx.offline_recognizer.OfflineRecognizer.from_wenet_ctc",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير": "sherpa_onnx.online_recognizer.OnlineRecognizer",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_إنشاء_تدفق": "sherpa_onnx.online_recognizer.OnlineRecognizer.create_stream",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_بدء_وقت": "sherpa_onnx.online_recognizer.OnlineRecognizer.start_time",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_توكينس": "sherpa_onnx.online_recognizer.OnlineRecognizer.tokens",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_تيميستامبس": "sherpa_onnx.online_recognizer.OnlineRecognizer.timestamps",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة": "sherpa_onnx.online_recognizer.OnlineRecognizer.get_result",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة_اس_جسون_نص": "sherpa_onnx.online_recognizer.OnlineRecognizer.get_result_as_json_string",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة_كل": "sherpa_onnx.online_recognizer.OnlineRecognizer.get_result_all",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ديكود_تدفق": "sherpa_onnx.online_recognizer.OnlineRecognizer.decode_stream",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ديكود_ستريمس": "sherpa_onnx.online_recognizer.OnlineRecognizer.decode_streams",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ريسيت": "sherpa_onnx.online_recognizer.OnlineRecognizer.reset",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_بارافورمير": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_paraformer",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_ت_واحد_كتك": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_t_one_ctc",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_ترانسدوسير": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_transducer",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_زيبفورمير_2_كتك": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_zipformer2_ctc",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_نيمو_كتك": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_nemo_ctc",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_وينيت_كتك": "sherpa_onnx.online_recognizer.OnlineRecognizer.from_wenet_ctc",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_كونتيكست_سكوريس": "sherpa_onnx.online_recognizer.OnlineRecognizer.context_scores",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_لم_بروبس": "sherpa_onnx.online_recognizer.OnlineRecognizer.lm_probs",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_هل_ريدي": "sherpa_onnx.online_recognizer.OnlineRecognizer.is_ready",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_هل_يندبوينت": "sherpa_onnx.online_recognizer.OnlineRecognizer.is_endpoint",
    "شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_يس_بروبس": "sherpa_onnx.online_recognizer.OnlineRecognizer.ys_probs",
}

SHERPA_ONNX_CORE_CONSTS = {
}

IMPORT_MODULES = ['sherpa_onnx', 'sherpa_onnx.display', 'sherpa_onnx.keyword_spotter', 'sherpa_onnx.offline_recognizer', 'sherpa_onnx.online_recognizer', 'sherpa_onnx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sherpa_onnx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHERPA_ONNX_CORE_HELP = [
    "# sherpa_onnx_core - مكتبة sherpa_onnx للغة APL",
]

_SHERPA_ONNX_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sherpa_onnx_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHERPA_ONNX_CORE_CONSTS:
        return SHERPA_ONNX_CORE_CONSTS[word]
    if word in SHERPA_ONNX_CORE_FUNCS:
        return SHERPA_ONNX_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHERPA_ONNX_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHERPA_ONNX_CORE_TOKEN.sub(_sherpa_onnx_core_replace, text)
