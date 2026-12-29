Last updated: 2026-12-07

# مكتبة sherpa_onnx_core للغة APL

مكتبة sherpa_onnx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sherpa_onnx`.

## التثبيت

```
عمار مكتبة تحميل sherpa_onnx_core
```

أو من داخل مشروعك:

```apl
استورد sherpa_onnx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sherpa_onnx`، فلازم تكون متسطبة:

```
pip install sherpa-onnx-core
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 62، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شيربا_ونكس_ديسبلي_امسح_كونسول` | `sherpa_onnx.display.clear_console` | دالة |
| `شيربا_ونكس_ديسبلي_جلب_كورينت_وقت` | `sherpa_onnx.display.get_current_time` | دالة |
| `شيربا_ونكس_ديسبلي_ديسبلي` | `sherpa_onnx.display.Display` | دالة |
| `شيربا_ونكس_ديسبلي_ديسبلي_حدّث_نص` | `sherpa_onnx.display.Display.update_text` | دالة |
| `شيربا_ونكس_ديسبلي_ديسبلي_ديسبلي` | `sherpa_onnx.display.Display.display` | دالة |
| `شيربا_ونكس_ديسبلي_ديسبلي_فيناليز_كورينت_سينتينك` | `sherpa_onnx.display.Display.finalize_current_sentence` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير` | `sherpa_onnx.keyword_spotter.KeywordSpotter` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_إنشاء_تدفق` | `sherpa_onnx.keyword_spotter.KeywordSpotter.create_stream` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_توكينس` | `sherpa_onnx.keyword_spotter.KeywordSpotter.tokens` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_تيميستامبس` | `sherpa_onnx.keyword_spotter.KeywordSpotter.timestamps` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_جلب_نتيجة` | `sherpa_onnx.keyword_spotter.KeywordSpotter.get_result` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ديكود_تدفق` | `sherpa_onnx.keyword_spotter.KeywordSpotter.decode_stream` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ديكود_ستريمس` | `sherpa_onnx.keyword_spotter.KeywordSpotter.decode_streams` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_ريسيت_تدفق` | `sherpa_onnx.keyword_spotter.KeywordSpotter.reset_stream` | دالة |
| `شيربا_ونكس_كيورد_سبوتير_كيورد_سبوتير_هل_ريدي` | `sherpa_onnx.keyword_spotter.KeywordSpotter.is_ready` | دالة |
| `شيربا_ونكس_وتيلس_نص_2_توكين` | `sherpa_onnx.utils.text2token` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير` | `sherpa_onnx.offline_recognizer.OfflineRecognizer` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_إنشاء_تدفق` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.create_stream` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_ديكود_تدفق` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.decode_stream` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_ديكود_ستريمس` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.decode_streams` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_بارافورمير` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_paraformer` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_تدن_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_tdnn_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ترانسدوسير` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_transducer` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_تيليسبيتش_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_telespeech_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_دولفين_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_dolphin_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_زيبفورمير_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_zipformer_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_سينس_فويك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_sense_voice` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فوناسر_نانو` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_funasr_nano` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فير_ريد_اسر` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_fire_red_asr` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_فير_ريد_اسر_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_fire_red_asr_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_قوين_3_اسر` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_qwen3_asr` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_كوهير_ترانسكريب` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_cohere_transcribe` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_مونشين` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_moonshine` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_مونشين_ف_2` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_moonshine_v2` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ميداسر_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_medasr_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_نيمو_كاناري` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_nemo_canary` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_نيمو_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_nemo_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_ومنيلينجوال_اسر_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_omnilingual_asr_ctc` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_وهيسبير` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_whisper` | دالة |
| `شيربا_ونكس_وفلين_ريكوجنيزير_وفلين_ريكوجنيزير_فروم_وينيت_كتك` | `sherpa_onnx.offline_recognizer.OfflineRecognizer.from_wenet_ctc` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير` | `sherpa_onnx.online_recognizer.OnlineRecognizer` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_إنشاء_تدفق` | `sherpa_onnx.online_recognizer.OnlineRecognizer.create_stream` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_بدء_وقت` | `sherpa_onnx.online_recognizer.OnlineRecognizer.start_time` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_توكينس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.tokens` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_تيميستامبس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.timestamps` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة` | `sherpa_onnx.online_recognizer.OnlineRecognizer.get_result` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة_اس_جسون_نص` | `sherpa_onnx.online_recognizer.OnlineRecognizer.get_result_as_json_string` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_جلب_نتيجة_كل` | `sherpa_onnx.online_recognizer.OnlineRecognizer.get_result_all` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ديكود_تدفق` | `sherpa_onnx.online_recognizer.OnlineRecognizer.decode_stream` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ديكود_ستريمس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.decode_streams` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_ريسيت` | `sherpa_onnx.online_recognizer.OnlineRecognizer.reset` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_بارافورمير` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_paraformer` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_ت_واحد_كتك` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_t_one_ctc` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_ترانسدوسير` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_transducer` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_زيبفورمير_2_كتك` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_zipformer2_ctc` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_نيمو_كتك` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_nemo_ctc` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_فروم_وينيت_كتك` | `sherpa_onnx.online_recognizer.OnlineRecognizer.from_wenet_ctc` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_كونتيكست_سكوريس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.context_scores` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_لم_بروبس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.lm_probs` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_هل_ريدي` | `sherpa_onnx.online_recognizer.OnlineRecognizer.is_ready` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_هل_يندبوينت` | `sherpa_onnx.online_recognizer.OnlineRecognizer.is_endpoint` | دالة |
| `شيربا_ونكس_ونلين_ريكوجنيزير_ونلين_ريكوجنيزير_يس_بروبس` | `sherpa_onnx.online_recognizer.OnlineRecognizer.ys_probs` | دالة |
