"""مولّد تلقائياً — مكتبة teamcity_messages لـ APL.

مكتبة teamcity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية teamcity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEAMCITY_MESSAGES_FUNCS = {
    "تيمسيتي_بيتيست_بلوجين_بيتيست_ادوبتيون": "teamcity.pytest_plugin.pytest_addoption",
    "تيمسيتي_بيتيست_بلوجين_بيتيست_كونفيجور": "teamcity.pytest_plugin.pytest_configure",
    "تيمسيتي_بيتيست_بلوجين_بيتيست_ونكونفيجور": "teamcity.pytest_plugin.pytest_unconfigure",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس": "teamcity.pytest_plugin.EchoTeamCityMessages",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_اسيرتريبر_كومبار": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_assertrepr_compare",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_تيرمينال_سوماري": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_terminal_summary",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_بروتوكول": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_protocol",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_لوجريبورت": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_logreport",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_لوجستارت": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_logstart",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_كوليكتريبورت": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_collectreport",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_كوليكتيون_فينيش": "teamcity.pytest_plugin.EchoTeamCityMessages.pytest_collection_finish",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_جلب_يد_فروم_لوكاتيون": "teamcity.pytest_plugin.EchoTeamCityMessages.get_id_from_location",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_اوتبوت": "teamcity.pytest_plugin.EchoTeamCityMessages.report_test_output",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_سكيب": "teamcity.pytest_plugin.EchoTeamCityMessages.report_test_skip",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_فيلور": "teamcity.pytest_plugin.EchoTeamCityMessages.report_test_failure",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_فينيشيد": "teamcity.pytest_plugin.EchoTeamCityMessages.report_test_finished",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_يملك_اوتبوت": "teamcity.pytest_plugin.EchoTeamCityMessages.report_has_output",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_فورمات_تيست_يد": "teamcity.pytest_plugin.EchoTeamCityMessages.format_test_id",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_فورمات_لوكاتيون": "teamcity.pytest_plugin.EchoTeamCityMessages.format_location",
    "تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ينسور_تيست_بدء_ريبورتيد": "teamcity.pytest_plugin.EchoTeamCityMessages.ensure_test_start_reported",
    "تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير": "teamcity.pylint_reporter.TeamCityReporter",
    "تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_ديسبلي_ريبورتس": "teamcity.pylint_reporter.TeamCityReporter.display_reports",
    "تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_ريبورت_ميساج_نوع": "teamcity.pylint_reporter.TeamCityReporter.report_message_type",
    "تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_هاندل_ميساج": "teamcity.pylint_reporter.TeamCityReporter.handle_message",
    "تيمسيتي_بيلينت_ريبورتير_جلب_ميساج_ديسكريبتيون": "teamcity.pylint_reporter.get_message_description",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير": "teamcity.jb_behave_formatter.TeamcityFormatter",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_ستيب": "teamcity.jb_behave_formatter.TeamcityFormatter.step",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_سيناريو": "teamcity.jb_behave_formatter.TeamcityFormatter.scenario",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_طابق": "teamcity.jb_behave_formatter.TeamcityFormatter.match",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_فيتور": "teamcity.jb_behave_formatter.TeamcityFormatter.feature",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_نتيجة": "teamcity.jb_behave_formatter.TeamcityFormatter.result",
    "تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_يوف": "teamcity.jb_behave_formatter.TeamcityFormatter.eof",
    "تيمسيتي_جب_لوكال_يكسك_ستور_جلب_استثناء": "teamcity.jb_local_exc_store.get_exception",
    "تيمسيتي_جب_لوكال_يكسك_ستور_ستور_استثناء": "teamcity.jb_local_exc_store.store_exception",
    "تيمسيتي_دجانجو_تيمسيتي_دجانجو_رونير": "teamcity.django.TeamcityDjangoRunner",
    "تيمسيتي_دجانجو_تيمسيتي_دجانجو_رونير_شغّل_سويت": "teamcity.django.TeamcityDjangoRunner.run_suite",
    "تيمسيتي_ديف_تولس_باتش_ونيتيست_ديف": "teamcity.diff_tools.patch_unittest_diff",
    "تيمسيتي_ديف_تولس_ديسيرياليز_خطأ": "teamcity.diff_tools.deserialize_error",
    "تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ": "teamcity.diff_tools.EqualsAssertionError",
    "تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_ديسيرياليز_خطأ": "teamcity.diff_tools.EqualsAssertionError.deserialize_error",
    "تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_كان_بي_سيرياليزيد": "teamcity.diff_tools.EqualsAssertionError.can_be_serialized",
    "تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت": "teamcity.flake8_v2_plugin.TeamcityReport",
    "تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_أضف_خيارات": "teamcity.flake8_v2_plugin.TeamcityReport.add_options",
    "تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_بارس_خيارات": "teamcity.flake8_v2_plugin.TeamcityReport.parse_options",
    "تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_جلب_ملف_ريسولتس": "teamcity.flake8_v2_plugin.TeamcityReport.get_file_results",
    "تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_ضبط_خيار_رد_نداء": "teamcity.flake8_v2_plugin.TeamcityReport.set_option_callback",
    "تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت": "teamcity.flake8_v3_plugin.TeamcityReport",
    "تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_أضف_خيارات": "teamcity.flake8_v3_plugin.TeamcityReport.add_options",
    "تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_بارس_خيارات": "teamcity.flake8_v3_plugin.TeamcityReport.parse_options",
    "تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_فورمات": "teamcity.flake8_v3_plugin.TeamcityReport.format",
    "تيمسيتي_كومون_إلى_ونيكود": "teamcity.common.to_unicode",
    "تيمسيتي_كومون_جلب_استثناء_ميساج": "teamcity.common.get_exception_message",
    "تيمسيتي_كومون_جلب_اوتبوت_ينكودينج": "teamcity.common.get_output_encoding",
    "تيمسيتي_كومون_جلب_كلاس_فولنام": "teamcity.common.get_class_fullname",
    "تيمسيتي_كومون_حد_اوتبوت": "teamcity.common.limit_output",
    "تيمسيتي_كومون_فرّغ_تيست_ستداوت": "teamcity.common.dump_test_stdout",
    "تيمسيتي_كومون_فرّغ_تيست_ستدير": "teamcity.common.dump_test_stderr",
    "تيمسيتي_كومون_فلوشينج_نص_IO": "teamcity.common.FlushingStringIO",
    "تيمسيتي_كومون_فلوشينج_نص_IO_اكتب": "teamcity.common.FlushingStringIO.write",
    "تيمسيتي_كومون_فلوشينج_نص_IO_فلوش": "teamcity.common.FlushingStringIO.flush",
    "تيمسيتي_كومون_قسّم_اوتبوت": "teamcity.common.split_output",
    "تيمسيتي_كومون_كونفيرت_خطأ_إلى_نص": "teamcity.common.convert_error_to_string",
    "تيمسيتي_كومون_هل_نص": "teamcity.common.is_string",
    "تيمسيتي_كونتيكست_ماناجيرس_بروجريس": "teamcity.context_managers.progress",
    "تيمسيتي_كونتيكست_ماناجيرس_بلوك": "teamcity.context_managers.block",
    "تيمسيتي_كونتيكست_ماناجيرس_تيست": "teamcity.context_managers.test",
    "تيمسيتي_كونتيكست_ماناجيرس_تيست_سويت": "teamcity.context_managers.testSuite",
    "تيمسيتي_كونتيكست_ماناجيرس_سيرفيك_ميساجيس_ديسابليد": "teamcity.context_managers.serviceMessagesDisabled",
    "تيمسيتي_كونتيكست_ماناجيرس_سيرفيك_ميساجيس_ينابليد": "teamcity.context_managers.serviceMessagesEnabled",
    "تيمسيتي_كونتيكست_ماناجيرس_كومبيلاتيون": "teamcity.context_managers.compilation",
    "تيمسيتي_ميساجيس_إعادة_محاولة_عند_يجين": "teamcity.messages.retry_on_EAGAIN",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس": "teamcity.messages.TeamcityServiceMessages",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس": "teamcity.messages.TeamcityServiceMessages.progress",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_بدء": "teamcity.messages.TeamcityServiceMessages.progressStart",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_فينيش": "teamcity.messages.TeamcityServiceMessages.progressFinish",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_ميساج": "teamcity.messages.TeamcityServiceMessages.progressMessage",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك": "teamcity.messages.TeamcityServiceMessages.block",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك_كلوسيد": "teamcity.messages.TeamcityServiceMessages.blockClosed",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك_وبينيد": "teamcity.messages.TeamcityServiceMessages.blockOpened",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بوبليش_ارتيفاكتس": "teamcity.messages.TeamcityServiceMessages.publishArtifacts",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_بروبليم": "teamcity.messages.TeamcityServiceMessages.buildProblem",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتوس": "teamcity.messages.TeamcityServiceMessages.buildStatus",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_أسطر_كوفيريد": "teamcity.messages.TeamcityServiceMessages.buildStatisticLinesCovered",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_أسطر_ونكوفيريد": "teamcity.messages.TeamcityServiceMessages.buildStatisticLinesUncovered",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_إجمالي_أسطر": "teamcity.messages.TeamcityServiceMessages.buildStatisticTotalLines",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست": "teamcity.messages.TeamcityServiceMessages.test",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستارتيد": "teamcity.messages.TeamcityServiceMessages.testStarted",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستد_اوت": "teamcity.messages.TeamcityServiceMessages.testStdOut",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستد_ير": "teamcity.messages.TeamcityServiceMessages.testStdErr",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت": "teamcity.messages.TeamcityServiceMessages.testSuite",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت_ستارتيد": "teamcity.messages.TeamcityServiceMessages.testSuiteStarted",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت_فينيشيد": "teamcity.messages.TeamcityServiceMessages.testSuiteFinished",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_عدد": "teamcity.messages.TeamcityServiceMessages.testCount",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_فيليد": "teamcity.messages.TeamcityServiceMessages.testFailed",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_فينيشيد": "teamcity.messages.TeamcityServiceMessages.testFinished",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_يجنوريد": "teamcity.messages.TeamcityServiceMessages.testIgnored",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ديسابل_سيرفيك_ميساجيس": "teamcity.messages.TeamcityServiceMessages.disableServiceMessages",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ديكود": "teamcity.messages.TeamcityServiceMessages.decode",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سوب_تيست_بلوك_وبينيد": "teamcity.messages.TeamcityServiceMessages.subTestBlockOpened",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سيرفيك_ميساجيس_ديسابليد": "teamcity.messages.TeamcityServiceMessages.serviceMessagesDisabled",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سيرفيك_ميساجيس_ينابليد": "teamcity.messages.TeamcityServiceMessages.serviceMessagesEnabled",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ضبط_باراميتير": "teamcity.messages.TeamcityServiceMessages.setParameter",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كوستوم_ميساج": "teamcity.messages.TeamcityServiceMessages.customMessage",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون": "teamcity.messages.TeamcityServiceMessages.compilation",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون_ستارتيد": "teamcity.messages.TeamcityServiceMessages.compilationStarted",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون_فينيشيد": "teamcity.messages.TeamcityServiceMessages.compilationFinished",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ميساج": "teamcity.messages.TeamcityServiceMessages.message",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_يسكاب_قيمة": "teamcity.messages.TeamcityServiceMessages.escapeValue",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_يمبورت_بيانات": "teamcity.messages.TeamcityServiceMessages.importData",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ينابل_سيرفيك_ميساجيس": "teamcity.messages.TeamcityServiceMessages.enableServiceMessages",
    "تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ينكود": "teamcity.messages.TeamcityServiceMessages.encode",
    "تيمسيتي_ميساجيس_يسكاب_قيمة": "teamcity.messages.escape_value",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت": "teamcity.nose_report.TeamcityReport",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_خطأ": "teamcity.nose_report.TeamcityReport.addError",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_سوكسيس": "teamcity.nose_report.TeamcityReport.addSuccess",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_فيلور": "teamcity.nose_report.TeamcityReport.addFailure",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بدء_تيست": "teamcity.nose_report.TeamcityReport.startTest",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بريبار_تيست_رونير": "teamcity.nose_report.TeamcityReport.prepareTestRunner",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بريبار_تيست_لودير": "teamcity.nose_report.TeamcityReport.prepareTestLoader",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_جلب_تيست_يد": "teamcity.nose_report.TeamcityReport.get_test_id",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_خيارات": "teamcity.nose_report.TeamcityReport.options",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_ستارتيد": "teamcity.nose_report.TeamcityReport.report_started",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_فيل": "teamcity.nose_report.TeamcityReport.report_fail",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_فينيش": "teamcity.nose_report.TeamcityReport.report_finish",
    "تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_كونفيجور": "teamcity.nose_report.TeamcityReport.configure",
    "تيمسيتي_هل_رونينج_وندير_تيمسيتي": "teamcity.is_running_under_teamcity",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_رونير": "teamcity.unittestpy.TeamcityTestRunner",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_رونير_شغّل": "teamcity.unittestpy.TeamcityTestRunner.run",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة": "teamcity.unittestpy.TeamcityTestResult",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_خطأ": "teamcity.unittestpy.TeamcityTestResult.addError",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سكيب": "teamcity.unittestpy.TeamcityTestResult.addSkip",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوب_تيست": "teamcity.unittestpy.TeamcityTestResult.addSubTest",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوبتيست_فيلور": "teamcity.unittestpy.TeamcityTestResult.add_subtest_failure",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوكسيس": "teamcity.unittestpy.TeamcityTestResult.addSuccess",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_فيلور": "teamcity.unittestpy.TeamcityTestResult.addFailure",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_ونيكسبيكتيد_سوكسيس": "teamcity.unittestpy.TeamcityTestResult.addUnexpectedSuccess",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_يكسبيكتيد_فيلور": "teamcity.unittestpy.TeamcityTestResult.addExpectedFailure",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_إيقاف_تيست": "teamcity.unittestpy.TeamcityTestResult.stopTest",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_بدء_تيست": "teamcity.unittestpy.TeamcityTestResult.startTest",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_برينت_يرورس": "teamcity.unittestpy.TeamcityTestResult.printErrors",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_تيست_يد_ويث_ديسكريبتيون": "teamcity.unittestpy.TeamcityTestResult.get_test_id_with_description",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_سوبتيست_بلوك_يد": "teamcity.unittestpy.TeamcityTestResult.get_subtest_block_id",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_سوبتيست_فيلور": "teamcity.unittestpy.TeamcityTestResult.get_subtest_failure",
    "تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_ريبورت_فيل": "teamcity.unittestpy.TeamcityTestResult.report_fail",
}

TEAMCITY_MESSAGES_CONSTS = {
    "تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_NOT_EQ_SEP": "teamcity.diff_tools.EqualsAssertionError.NOT_EQ_SEP",
    "تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_ميساج_SEP": "teamcity.diff_tools.EqualsAssertionError.MESSAGE_SEP",
    "تيمسيتي_كومون_PY2": "teamcity.common.PY2",
    "تيمسيتي_نوس_ريبورت_كونتيكست_SUITE_FQN": "teamcity.nose_report.CONTEXT_SUITE_FQN",
}

IMPORT_MODULES = ['teamcity', 'teamcity.common', 'teamcity.context_managers', 'teamcity.diff_tools', 'teamcity.django', 'teamcity.flake8_v2_plugin', 'teamcity.flake8_v3_plugin', 'teamcity.jb_behave_formatter', 'teamcity.jb_local_exc_store', 'teamcity.messages', 'teamcity.nose_report', 'teamcity.pylint_reporter', 'teamcity.pytest_plugin', 'teamcity.unittestpy']
IMPORT_CHECK = r"(?<![\w.])(?:teamcity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEAMCITY_MESSAGES_HELP = [
    "# teamcity_messages - مكتبة teamcity للغة APL",
]

_TEAMCITY_MESSAGES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _teamcity_messages_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEAMCITY_MESSAGES_CONSTS:
        return TEAMCITY_MESSAGES_CONSTS[word]
    if word in TEAMCITY_MESSAGES_FUNCS:
        return TEAMCITY_MESSAGES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEAMCITY_MESSAGES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEAMCITY_MESSAGES_TOKEN.sub(_teamcity_messages_replace, text)
