"""مولّد تلقائياً — مكتبة hypothesis_crosshair لـ APL.

مكتبة hypothesis_crosshair_provider للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hypothesis_crosshair_provider، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYPOTHESIS_CROSSHAIR_FUNCS = {
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تارجيت_استثناء": "hypothesis_crosshair_provider.crosshair_provider_test.TargetException",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_أبداً_ستوبس_فور_لاك_من_ديسكوفيري_حسب_افتراضي": "hypothesis_crosshair_provider.crosshair_provider_test.test_never_stops_for_lack_of_discovery_by_default",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_باسيك_لوب": "hypothesis_crosshair_provider.crosshair_provider_test.test_basic_loop",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_بروفيدير_كونفورمانك_كروسشير": "hypothesis_crosshair_provider.crosshair_provider_test.test_provider_conformance_crosshair",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_بوست_شغّل_ديسيسيونس_دو_نوت_جرو_ث_سيرتش_تري": "hypothesis_crosshair_provider.crosshair_provider_test.test_post_run_decisions_do_not_grow_the_search_tree",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_بوست_شغّل_قيمة_يكسبورت": "hypothesis_crosshair_provider.crosshair_provider_test.test_post_run_value_export",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_دراو_بولين_فولوس_ب": "hypothesis_crosshair_provider.crosshair_provider_test.test_draw_boolean_follows_p",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ريبلي_تشويسيس_ريكوردس_برانتشيس_فور_لاتير_يتيراتيونس": "hypothesis_crosshair_provider.crosshair_provider_test.test_replay_choices_records_branches_for_later_iterations",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ريبلي_تشويسيس_ستيرس_وسير_كود_إلى_كوربوس_قيم": "hypothesis_crosshair_provider.crosshair_provider_test.test_replay_choices_steers_user_code_to_corpus_values",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ريبلي_تشويسيس_سورفاسيس_يكسيبتيونس": "hypothesis_crosshair_provider.crosshair_provider_test.test_replay_choices_surfaces_exceptions",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ريبلي_تشويسيس_مولتيبل_سيدس_ثين_سيمبوليك": "hypothesis_crosshair_provider.crosshair_provider_test.test_replay_choices_multiple_seeds_then_symbolic",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ريبلي_تشويسيس_نوع_ميسماتش_ليفيس_سيمبوليك_فري": "hypothesis_crosshair_provider.crosshair_provider_test.test_replay_choices_type_mismatch_leaves_symbolic_free",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ستوبس_بعد_تو_كثير_يتيراتيونس_ويثاوت_جديد_كود_لوكاتيونس": "hypothesis_crosshair_provider.crosshair_provider_test.test_stops_after_too_many_iterations_without_new_code_locations",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ستوبينج_فالس_باك_إلى_هيبوثيسيس_بروفيدير": "hypothesis_crosshair_provider.crosshair_provider_test.test_stopping_falls_back_to_hypothesis_provider",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_قيمة_يكسبورت_ويث_نو_ديسيسيونس": "hypothesis_crosshair_provider.crosshair_provider_test.test_value_export_with_no_decisions",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_نص_دراو_ويث_نو_ينتيرفالس": "hypothesis_crosshair_provider.crosshair_provider_test.test_string_draw_with_no_intervals",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ونسات_دورينج_ريليزاتيون": "hypothesis_crosshair_provider.crosshair_provider_test.test_unsat_during_realization",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ونسات_دورينج_وسير_استثناء_ريليزاتيون": "hypothesis_crosshair_provider.crosshair_provider_test.test_unsat_during_user_exception_realization",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_يكسبورت_ميد_شغّل_دويس_نوت_جرو_ث_سيرتش_تري": "hypothesis_crosshair_provider.crosshair_provider_test.test_export_mid_run_does_not_grow_the_search_tree",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_تيست_تيست_ينفاليد_أقصى_ونينتيريستينج_يتيراتيونس": "hypothesis_crosshair_provider.crosshair_provider_test.test_invalid_max_uninteresting_iterations",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_سبان_تراكير": "hypothesis_crosshair_provider.crosshair_provider.SpanTracker",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_سبان_تراكير_ديبث": "hypothesis_crosshair_provider.crosshair_provider.SpanTracker.depth",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_سبان_تراكير_سبان_بدء": "hypothesis_crosshair_provider.crosshair_provider.SpanTracker.span_start",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_سبان_تراكير_سبان_نهاية": "hypothesis_crosshair_provider.crosshair_provider.SpanTracker.span_end",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_بوبل_ستاتوس": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.bubble_status",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_بوست_تيست_كاس_كونتيكست_ماناجير": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.post_test_case_context_manager",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_بير_تيست_كاس_كونتيكست_ماناجير": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.per_test_case_context_manager",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_دراو_بايتات": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.draw_bytes",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_دراو_بولين": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.draw_boolean",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_دراو_عشري": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.draw_float",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_دراو_نص": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.draw_string",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_دراو_ينتيجير": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.draw_integer",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_ريبلي_تشويسيس": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.replay_choices",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_ريليز": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.realize",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_سبان_بدء": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.span_start",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_سبان_نهاية": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.span_end",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_ضبط_كومبليتيون": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.set_completion",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_هاندل_وسير_استثناء": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.handle_user_exception",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_كروس_هير_بريميتيف_بروفيدير_وبسيرف_تيست_كاس": "hypothesis_crosshair_provider.crosshair_provider.CrossHairPrimitiveProvider.observe_test_case",
    "هيبوثيسيس_كروسشير_بروفيدير_كروسشير_بروفيدير_هل_نيجاتيف": "hypothesis_crosshair_provider.crosshair_provider.is_negative",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_بروكسي_ينتوليرانك": "hypothesis_crosshair_provider.end_to_end_test.test_proxy_intolerance",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_تاريخ": "hypothesis_crosshair_provider.end_to_end_test.test_date",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_داتيتيميس_كان_جينيرات_ين_فيو_يتيراتيونس": "hypothesis_crosshair_provider.end_to_end_test.test_datetimes_can_generate_in_few_iterations",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_صحيح": "hypothesis_crosshair_provider.end_to_end_test.test_int",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_ضبط": "hypothesis_crosshair_provider.end_to_end_test.test_set",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_عشري": "hypothesis_crosshair_provider.end_to_end_test.test_float",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_عشري_اوت_من_باوندس": "hypothesis_crosshair_provider.end_to_end_test.test_float_out_of_bounds",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_عشري_كان_برودوك_نان": "hypothesis_crosshair_provider.end_to_end_test.test_float_can_produce_nan",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_عشري_ين_باوندس": "hypothesis_crosshair_provider.end_to_end_test.test_float_in_bounds",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_قائمة": "hypothesis_crosshair_provider.end_to_end_test.test_list",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_قاموس": "hypothesis_crosshair_provider.end_to_end_test.test_dict",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_منطقي_بروبابيليتيس": "hypothesis_crosshair_provider.end_to_end_test.test_bool_probabilities",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_نص": "hypothesis_crosshair_provider.end_to_end_test.test_string",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_نونريبريسينتابل_عشري_باوند_هل_نوت_ريبورتيد_اس_ينفاليد_ارجومينت": "hypothesis_crosshair_provider.end_to_end_test.test_nonrepresentable_float_bound_is_not_reported_as_invalid_argument",
    "هيبوثيسيس_كروسشير_بروفيدير_نهاية_إلى_نهاية_تيست_تيست_ينكومبليت_يكسهاوستيون_دويس_نوت_كليم_فيريفيد": "hypothesis_crosshair_provider.end_to_end_test.test_incomplete_exhaustion_does_not_claim_verified",
}

HYPOTHESIS_CROSSHAIR_CONSTS = {
}

IMPORT_MODULES = ['hypothesis_crosshair_provider', 'hypothesis_crosshair_provider.crosshair_provider', 'hypothesis_crosshair_provider.crosshair_provider_test', 'hypothesis_crosshair_provider.end_to_end_test']
IMPORT_CHECK = r"(?<![\w.])(?:hypothesis_crosshair_provider)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYPOTHESIS_CROSSHAIR_HELP = [
    "# hypothesis_crosshair - مكتبة hypothesis_crosshair_provider للغة APL",
]

_HYPOTHESIS_CROSSHAIR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hypothesis_crosshair_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYPOTHESIS_CROSSHAIR_CONSTS:
        return HYPOTHESIS_CROSSHAIR_CONSTS[word]
    if word in HYPOTHESIS_CROSSHAIR_FUNCS:
        return HYPOTHESIS_CROSSHAIR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYPOTHESIS_CROSSHAIR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYPOTHESIS_CROSSHAIR_TOKEN.sub(_hypothesis_crosshair_replace, text)
