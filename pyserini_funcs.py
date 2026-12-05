"""مولّد تلقائياً — مكتبة pyserini لـ APL.

مكتبة pyserini للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyserini، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSERINI_FUNCS = {
    "بيسيريني_2_كر_اتوميك_اقرأ_ملف": "pyserini.2cr.atomic.read_file",
    "بيسيريني_2_كر_اتوميك_برينت_ريسولتس": "pyserini.2cr.atomic.print_results",
    "بيسيريني_2_كر_اتوميك_جلب_كونديتيونس": "pyserini.2cr.atomic.get_conditions",
    "بيسيريني_2_كر_اتوميك_جينيرات_ريبورت": "pyserini.2cr.atomic.generate_report",
    "بيسيريني_2_كر_اتوميك_شغّل_كونديتيونس": "pyserini.2cr.atomic.run_conditions",
    "بيسيريني_2_كر_اتوميك_فورمات_شغّل_كوماند": "pyserini.2cr.atomic.format_run_command",
    "بيسيريني_2_كر_اتوميك_فورمات_يفال_كوماند": "pyserini.2cr.atomic.format_eval_command",
    "بيسيريني_2_كر_اتوميك_قائمة_كونديتيونس": "pyserini.2cr.atomic.list_conditions",
    "بيسيريني_2_كر_اتوميك_قائمة_موديلس": "pyserini.2cr.atomic.list_models",
    "بيسيريني_2_كر_بريغت_اقرأ_ملف": "pyserini.2cr.bright.read_file",
    "بيسيريني_2_كر_بريغت_جينيرات_ريبورت": "pyserini.2cr.bright.generate_report",
    "بيسيريني_2_كر_بريغت_شغّل_كونديتيونس": "pyserini.2cr.bright.run_conditions",
    "بيسيريني_2_كر_بريغت_فورمات_شغّل_كوماند": "pyserini.2cr.bright.format_run_command",
    "بيسيريني_2_كر_بريغت_فورمات_يفال_كوماند": "pyserini.2cr.bright.format_eval_command",
    "بيسيريني_2_كر_بريغت_قائمة_داتاسيتس": "pyserini.2cr.bright.list_datasets",
    "بيسيريني_2_كر_بريغت_قائمة_كونديتيونس": "pyserini.2cr.bright.list_conditions",
    "بيسيريني_2_كر_بير_اقرأ_ملف": "pyserini.2cr.beir.read_file",
    "بيسيريني_2_كر_بير_جينيرات_ريبورت": "pyserini.2cr.beir.generate_report",
    "بيسيريني_2_كر_بير_شغّل_كونديتيونس": "pyserini.2cr.beir.run_conditions",
    "بيسيريني_2_كر_بير_فورمات_شغّل_كوماند": "pyserini.2cr.beir.format_run_command",
    "بيسيريني_2_كر_بير_فورمات_يفال_كوماند": "pyserini.2cr.beir.format_eval_command",
    "بيسيريني_2_كر_بير_قائمة_داتاسيتس": "pyserini.2cr.beir.list_datasets",
    "بيسيريني_2_كر_بير_قائمة_كونديتيونس": "pyserini.2cr.beir.list_conditions",
    "بيسيريني_2_كر_دس_اقرأ_ملف": "pyserini.2cr.dse.read_file",
    "بيسيريني_2_كر_دس_جينيرات_ريبورت": "pyserini.2cr.dse.generate_report",
    "بيسيريني_2_كر_دس_شغّل_كونديتيونس": "pyserini.2cr.dse.run_conditions",
    "بيسيريني_2_كر_دس_فورمات_شغّل_كوماند": "pyserini.2cr.dse.format_run_command",
    "بيسيريني_2_كر_دس_قائمة_داتاسيتس": "pyserini.2cr.dse.list_datasets",
    "بيسيريني_2_كر_دس_قائمة_كونديتيونس": "pyserini.2cr.dse.list_conditions",
    "بيسيريني_2_كر_سيرال_اقرأ_ملف": "pyserini.2cr.ciral.read_file",
    "بيسيريني_2_كر_سيرال_برينت_ريسولتس": "pyserini.2cr.ciral.print_results",
    "بيسيريني_2_كر_سيرال_جينيرات_تابل_روس": "pyserini.2cr.ciral.generate_table_rows",
    "بيسيريني_2_كر_سيرال_جينيرات_ريبورت": "pyserini.2cr.ciral.generate_report",
    "بيسيريني_2_كر_سيرال_شغّل_كونديتيونس": "pyserini.2cr.ciral.run_conditions",
    "بيسيريني_2_كر_سيرال_فورمات_شغّل_كوماند": "pyserini.2cr.ciral.format_run_command",
    "بيسيريني_2_كر_سيرال_فورمات_يفال_كوماند": "pyserini.2cr.ciral.format_eval_command",
    "بيسيريني_2_كر_سيرال_قائمة_كونديتيونس": "pyserini.2cr.ciral.list_conditions",
    "بيسيريني_2_كر_سيرال_يكستراكت_توبيك_فن_فروم_كمد": "pyserini.2cr.ciral.extract_topic_fn_from_cmd",
    "بيسيريني_2_كر_م_بير_اقرأ_ملف": "pyserini.2cr.m_beir.read_file",
    "بيسيريني_2_كر_م_بير_برينت_ريسولتس_حسب_متري_بوسيتيون": "pyserini.2cr.m_beir.print_results_by_metric_position",
    "بيسيريني_2_كر_م_بير_جينيرات_ريبورت": "pyserini.2cr.m_beir.generate_report",
    "بيسيريني_2_كر_م_بير_شغّل_كونديتيونس": "pyserini.2cr.m_beir.run_conditions",
    "بيسيريني_2_كر_م_بير_فورمات_شغّل_كوماند": "pyserini.2cr.m_beir.format_run_command",
    "بيسيريني_2_كر_م_بير_فورمات_يفال_كوماند": "pyserini.2cr.m_beir.format_eval_command",
    "بيسيريني_2_كر_م_بير_قائمة_كونديتيونس": "pyserini.2cr.m_beir.list_conditions",
    "بيسيريني_2_كر_مرتيدي_اقرأ_ملف": "pyserini.2cr.mrtydi.read_file",
    "بيسيريني_2_كر_مرتيدي_برينت_ريسولتس": "pyserini.2cr.mrtydi.print_results",
    "بيسيريني_2_كر_مرتيدي_جينيرات_تابل_روس": "pyserini.2cr.mrtydi.generate_table_rows",
    "بيسيريني_2_كر_مرتيدي_جينيرات_ريبورت": "pyserini.2cr.mrtydi.generate_report",
    "بيسيريني_2_كر_مرتيدي_شغّل_كونديتيونس": "pyserini.2cr.mrtydi.run_conditions",
    "بيسيريني_2_كر_مرتيدي_فورمات_شغّل_كوماند": "pyserini.2cr.mrtydi.format_run_command",
    "بيسيريني_2_كر_مرتيدي_فورمات_يفال_كوماند": "pyserini.2cr.mrtydi.format_eval_command",
    "بيسيريني_2_كر_مرتيدي_قائمة_كونديتيونس": "pyserini.2cr.mrtydi.list_conditions",
    "بيسيريني_2_كر_مسماركو_اقرأ_ملف": "pyserini.2cr.msmarco.read_file",
    "بيسيريني_2_كر_مسماركو_جد_مسماركو_تابل_توبيك_ضبط_مفتاح_ف_1": "pyserini.2cr.msmarco.find_msmarco_table_topic_set_key_v1",
    "بيسيريني_2_كر_مسماركو_جد_مسماركو_تابل_توبيك_ضبط_مفتاح_ف_2": "pyserini.2cr.msmarco.find_msmarco_table_topic_set_key_v2",
    "بيسيريني_2_كر_مسماركو_جينيرات_ريبورت": "pyserini.2cr.msmarco.generate_report",
    "بيسيريني_2_كر_مسماركو_شغّل_كونديتيونس": "pyserini.2cr.msmarco.run_conditions",
    "بيسيريني_2_كر_مسماركو_فلاكي_مفتاح": "pyserini.2cr.msmarco.FlakyKey",
    "بيسيريني_2_كر_مسماركو_فورمات_كوماند": "pyserini.2cr.msmarco.format_command",
    "بيسيريني_2_كر_مسماركو_فورمات_يفال_كوماند": "pyserini.2cr.msmarco.format_eval_command",
    "بيسيريني_2_كر_مسماركو_قائمة_كونديتيونس": "pyserini.2cr.msmarco.list_conditions",
    "بيسيريني_2_كر_ميب_اقرأ_ملف": "pyserini.2cr.mmeb.read_file",
    "بيسيريني_2_كر_ميب_برينت_ريسولتس_حسب_متري_بوسيتيون": "pyserini.2cr.mmeb.print_results_by_metric_position",
    "بيسيريني_2_كر_ميب_برينت_كوماند_بلوك": "pyserini.2cr.mmeb.print_command_block",
    "بيسيريني_2_كر_ميب_جلب_قسّم": "pyserini.2cr.mmeb.get_split",
    "بيسيريني_2_كر_ميب_جينيرات_ريبورت": "pyserini.2cr.mmeb.generate_report",
    "بيسيريني_2_كر_ميب_شغّل_كونديتيونس": "pyserini.2cr.mmeb.run_conditions",
    "بيسيريني_2_كر_ميب_فورمات_شغّل_كوماند": "pyserini.2cr.mmeb.format_run_command",
    "بيسيريني_2_كر_ميب_فورمات_يفال_كوماند": "pyserini.2cr.mmeb.format_eval_command",
    "بيسيريني_2_كر_ميب_قائمة_كونديتيونس": "pyserini.2cr.mmeb.list_conditions",
    "بيسيريني_2_كر_ميراكل_اقرأ_ملف": "pyserini.2cr.miracl.read_file",
    "بيسيريني_2_كر_ميراكل_برينت_ريسولتس": "pyserini.2cr.miracl.print_results",
    "بيسيريني_2_كر_ميراكل_جينيرات_تابل_روس": "pyserini.2cr.miracl.generate_table_rows",
    "بيسيريني_2_كر_ميراكل_جينيرات_ريبورت": "pyserini.2cr.miracl.generate_report",
    "بيسيريني_2_كر_ميراكل_شغّل_كونديتيونس": "pyserini.2cr.miracl.run_conditions",
    "بيسيريني_2_كر_ميراكل_فورمات_شغّل_كوماند": "pyserini.2cr.miracl.format_run_command",
    "بيسيريني_2_كر_ميراكل_فورمات_يفال_كوماند": "pyserini.2cr.miracl.format_eval_command",
    "بيسيريني_2_كر_ميراكل_قائمة_كونديتيونس": "pyserini.2cr.miracl.list_conditions",
    "بيسيريني_2_كر_ميراكل_يكستراكت_توبيك_فن_فروم_كمد": "pyserini.2cr.miracl.extract_topic_fn_from_cmd",
    "بيسيريني_2_كر_ودقا_اقرأ_ملف": "pyserini.2cr.odqa.read_file",
    "بيسيريني_2_كر_ودقا_برينت_ريسولتس": "pyserini.2cr.odqa.print_results",
    "بيسيريني_2_كر_ودقا_جينيرات_تابل_روس": "pyserini.2cr.odqa.generate_table_rows",
    "بيسيريني_2_كر_ودقا_جينيرات_ريبورت": "pyserini.2cr.odqa.generate_report",
    "بيسيريني_2_كر_ودقا_شغّل_كونديتيونس": "pyserini.2cr.odqa.run_conditions",
    "بيسيريني_2_كر_ودقا_فورمات_شغّل_كوماند": "pyserini.2cr.odqa.format_run_command",
    "بيسيريني_2_كر_ودقا_فورمات_كونفيرت_كوماند": "pyserini.2cr.odqa.format_convert_command",
    "بيسيريني_2_كر_ودقا_فورمات_هيبريد_سيرتش_كوماند": "pyserini.2cr.odqa.format_hybrid_search_command",
    "بيسيريني_2_كر_ودقا_فورمات_يفال_كوماند": "pyserini.2cr.odqa.format_eval_command",
    "بيسيريني_2_كر_ودقا_قائمة_كونديتيونس": "pyserini.2cr.odqa.list_conditions",
    "بيسيريني_توكينيز_جسون_كوليكتيون_اكتب_إلى_ملف": "pyserini.tokenize_json_collection.write_to_file",
    "بيسيريني_توكينيز_جسون_كوليكتيون_مين": "pyserini.tokenize_json_collection.main",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_سيتوب_بيسيريني_سيسيون": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.setup_pyserini_session",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_شغّل": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.run",
    "بيسيريني_سيرفير_مكب_بيسيريني_بريدج_بيسيريني_تولس_بريدج_هاندل_ميساج": "pyserini.server.mcp.pyserini_bridge.PyseriniToolsBridge.handle_message",
    "بيسيريني_مولتيثريدينج_ثريد_ساف_عدد": "pyserini.multithreading.ThreadSafeCount",
    "بيسيريني_مولتيثريدينج_ثريد_ساف_عدد_ينكريمينت": "pyserini.multithreading.ThreadSafeCount.increment",
    "بيسيريني_مولتيثريدينج_كاونتيرس": "pyserini.multithreading.Counters",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس": "pyserini.eval.evaluate_dpr_retrieval.Tokens",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_بوس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.pos",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_شريحة": "pyserini.eval.evaluate_dpr_retrieval.Tokens.slice",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_كلمات": "pyserini.eval.evaluate_dpr_retrieval.Tokens.words",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ليماس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.lemmas",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_نجرامس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.ngrams",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_وفسيتس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.offsets",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ونتوكينيز": "pyserini.eval.evaluate_dpr_retrieval.Tokens.untokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ينتيتي_جراوبس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.entity_groups",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_ينتيتيس": "pyserini.eval.evaluate_dpr_retrieval.Tokens.entities",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير_توكينيز": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينيزير_شوتدون": "pyserini.eval.evaluate_dpr_retrieval.Tokenizer.shutdown",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_ريجيكس_طابق": "pyserini.eval.evaluate_dpr_retrieval.regex_match",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_توكينيز": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_يفالوات_ريتريفال": "pyserini.eval.evaluate_dpr_retrieval.evaluate_retrieval",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_يملك_انسويرس": "pyserini.eval.evaluate_dpr_retrieval.has_answers",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_اقرأ_انوتاتيونس": "pyserini.eval.evaluate_qa_overlap_retrieval.read_annotations",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_اقرأ_جسونل": "pyserini.eval.evaluate_qa_overlap_retrieval.read_jsonl",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_بوس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.pos",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_شريحة": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.slice",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_كلمات": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.words",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ليماس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.lemmas",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_نجرامس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.ngrams",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_وفسيتس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.offsets",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ونتوكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.untokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ينتيتي_جراوبس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.entity_groups",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_ينتيتيس": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.entities",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير_توكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينيزير_شوتدون": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokenizer.shutdown",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_ريجيكس_طابق": "pyserini.eval.evaluate_qa_overlap_retrieval.regex_match",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_توكينيز": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.tokenize",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_يفالوات_ريتريفال": "pyserini.eval.evaluate_qa_overlap_retrieval.evaluate_retrieval",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_يملك_انسويرس": "pyserini.eval.evaluate_qa_overlap_retrieval.has_answers",
}

PYSERINI_CONSTS = {
    "بيسيريني_2_كر_ودقا_NQ_DKRR_RUN": "pyserini.2cr.odqa.NQ_DKRR_RUN",
    "بيسيريني_2_كر_ودقا_NQ_توبيكس": "pyserini.2cr.odqa.NQ_TOPICS",
    "بيسيريني_2_كر_ودقا_PRINT_NQ_توبيكس": "pyserini.2cr.odqa.PRINT_NQ_TOPICS",
    "بيسيريني_2_كر_ودقا_PRINT_TQA_توبيكس": "pyserini.2cr.odqa.PRINT_TQA_TOPICS",
    "بيسيريني_2_كر_ودقا_TQA_DKRR_RUN": "pyserini.2cr.odqa.TQA_DKRR_RUN",
    "بيسيريني_2_كر_ودقا_TQA_توبيكس": "pyserini.2cr.odqa.TQA_TOPICS",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_LEMMA": "pyserini.eval.evaluate_dpr_retrieval.Tokens.LEMMA",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_NER": "pyserini.eval.evaluate_dpr_retrieval.Tokens.NER",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_POS": "pyserini.eval.evaluate_dpr_retrieval.Tokens.POS",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_SPAN": "pyserini.eval.evaluate_dpr_retrieval.Tokens.SPAN",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_TEXT": "pyserini.eval.evaluate_dpr_retrieval.Tokens.TEXT",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_توكينس_TEXT_WS": "pyserini.eval.evaluate_dpr_retrieval.Tokens.TEXT_WS",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_ALPHA_NUM": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.ALPHA_NUM",
    "بيسيريني_يفال_يفالوات_دبر_ريتريفال_سيمبل_توكينيزير_NON_WS": "pyserini.eval.evaluate_dpr_retrieval.SimpleTokenizer.NON_WS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_LEMMA": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.LEMMA",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_NER": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.NER",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_POS": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.POS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_SPAN": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.SPAN",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_TEXT": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.TEXT",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_توكينس_TEXT_WS": "pyserini.eval.evaluate_qa_overlap_retrieval.Tokens.TEXT_WS",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_ديرنام": "pyserini.eval.evaluate_qa_overlap_retrieval.DIRNAME",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_ALPHA_NUM": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.ALPHA_NUM",
    "بيسيريني_يفال_يفالوات_قا_وفيرلاب_ريتريفال_سيمبل_توكينيزير_NON_WS": "pyserini.eval.evaluate_qa_overlap_retrieval.SimpleTokenizer.NON_WS",
}

IMPORT_MODULES = ['pyserini', 'pyserini.2cr.atomic', 'pyserini.2cr.beir', 'pyserini.2cr.bright', 'pyserini.2cr.ciral', 'pyserini.2cr.dse', 'pyserini.2cr.m_beir', 'pyserini.2cr.miracl', 'pyserini.2cr.mmeb', 'pyserini.2cr.mrtydi', 'pyserini.2cr.msmarco', 'pyserini.2cr.odqa', 'pyserini.eval.evaluate_dpr_retrieval', 'pyserini.eval.evaluate_qa_overlap_retrieval', 'pyserini.multithreading', 'pyserini.server.mcp.pyserini_bridge', 'pyserini.tokenize_json_collection']
IMPORT_CHECK = r"(?<![\w.])(?:pyserini)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSERINI_HELP = [
    "# pyserini - مكتبة pyserini للغة APL",
]

_PYSERINI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyserini_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSERINI_CONSTS:
        return PYSERINI_CONSTS[word]
    if word in PYSERINI_FUNCS:
        return PYSERINI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSERINI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSERINI_TOKEN.sub(_pyserini_replace, text)
