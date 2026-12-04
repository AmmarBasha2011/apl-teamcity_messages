# مكتبة teamcity_messages للغة APL

مكتبة teamcity للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `teamcity`.

## التثبيت

```
عمار مكتبة تحميل teamcity_messages
```

أو من داخل مشروعك:

```apl
استورد teamcity
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `teamcity`، فلازم تكون متسطبة:

```
pip install teamcity-messages
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 144، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيمسيتي_بيتيست_بلوجين_بيتيست_ادوبتيون` | `teamcity.pytest_plugin.pytest_addoption` | دالة |
| `تيمسيتي_بيتيست_بلوجين_بيتيست_كونفيجور` | `teamcity.pytest_plugin.pytest_configure` | دالة |
| `تيمسيتي_بيتيست_بلوجين_بيتيست_ونكونفيجور` | `teamcity.pytest_plugin.pytest_unconfigure` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس` | `teamcity.pytest_plugin.EchoTeamCityMessages` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_اسيرتريبر_كومبار` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_assertrepr_compare` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_تيرمينال_سوماري` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_terminal_summary` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_بروتوكول` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_protocol` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_لوجريبورت` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_logreport` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_رونتيست_لوجستارت` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_runtest_logstart` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_كوليكتريبورت` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_collectreport` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_بيتيست_كوليكتيون_فينيش` | `teamcity.pytest_plugin.EchoTeamCityMessages.pytest_collection_finish` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_جلب_يد_فروم_لوكاتيون` | `teamcity.pytest_plugin.EchoTeamCityMessages.get_id_from_location` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_اوتبوت` | `teamcity.pytest_plugin.EchoTeamCityMessages.report_test_output` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_سكيب` | `teamcity.pytest_plugin.EchoTeamCityMessages.report_test_skip` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_فيلور` | `teamcity.pytest_plugin.EchoTeamCityMessages.report_test_failure` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_تيست_فينيشيد` | `teamcity.pytest_plugin.EchoTeamCityMessages.report_test_finished` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ريبورت_يملك_اوتبوت` | `teamcity.pytest_plugin.EchoTeamCityMessages.report_has_output` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_فورمات_تيست_يد` | `teamcity.pytest_plugin.EchoTeamCityMessages.format_test_id` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_فورمات_لوكاتيون` | `teamcity.pytest_plugin.EchoTeamCityMessages.format_location` | دالة |
| `تيمسيتي_بيتيست_بلوجين_يتشو_تيم_سيتي_ميساجيس_ينسور_تيست_بدء_ريبورتيد` | `teamcity.pytest_plugin.EchoTeamCityMessages.ensure_test_start_reported` | دالة |
| `تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير` | `teamcity.pylint_reporter.TeamCityReporter` | دالة |
| `تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_ديسبلي_ريبورتس` | `teamcity.pylint_reporter.TeamCityReporter.display_reports` | دالة |
| `تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_ريبورت_ميساج_نوع` | `teamcity.pylint_reporter.TeamCityReporter.report_message_type` | دالة |
| `تيمسيتي_بيلينت_ريبورتير_تيم_سيتي_ريبورتير_هاندل_ميساج` | `teamcity.pylint_reporter.TeamCityReporter.handle_message` | دالة |
| `تيمسيتي_بيلينت_ريبورتير_جلب_ميساج_ديسكريبتيون` | `teamcity.pylint_reporter.get_message_description` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير` | `teamcity.jb_behave_formatter.TeamcityFormatter` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_ستيب` | `teamcity.jb_behave_formatter.TeamcityFormatter.step` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_سيناريو` | `teamcity.jb_behave_formatter.TeamcityFormatter.scenario` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_طابق` | `teamcity.jb_behave_formatter.TeamcityFormatter.match` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_فيتور` | `teamcity.jb_behave_formatter.TeamcityFormatter.feature` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_نتيجة` | `teamcity.jb_behave_formatter.TeamcityFormatter.result` | دالة |
| `تيمسيتي_جب_بيهاف_فورماتير_تيمسيتي_فورماتير_يوف` | `teamcity.jb_behave_formatter.TeamcityFormatter.eof` | دالة |
| `تيمسيتي_جب_لوكال_يكسك_ستور_جلب_استثناء` | `teamcity.jb_local_exc_store.get_exception` | دالة |
| `تيمسيتي_جب_لوكال_يكسك_ستور_ستور_استثناء` | `teamcity.jb_local_exc_store.store_exception` | دالة |
| `تيمسيتي_دجانجو_تيمسيتي_دجانجو_رونير` | `teamcity.django.TeamcityDjangoRunner` | دالة |
| `تيمسيتي_دجانجو_تيمسيتي_دجانجو_رونير_شغّل_سويت` | `teamcity.django.TeamcityDjangoRunner.run_suite` | دالة |
| `تيمسيتي_ديف_تولس_باتش_ونيتيست_ديف` | `teamcity.diff_tools.patch_unittest_diff` | دالة |
| `تيمسيتي_ديف_تولس_ديسيرياليز_خطأ` | `teamcity.diff_tools.deserialize_error` | دالة |
| `تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ` | `teamcity.diff_tools.EqualsAssertionError` | دالة |
| `تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_ديسيرياليز_خطأ` | `teamcity.diff_tools.EqualsAssertionError.deserialize_error` | دالة |
| `تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_كان_بي_سيرياليزيد` | `teamcity.diff_tools.EqualsAssertionError.can_be_serialized` | دالة |
| `تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت` | `teamcity.flake8_v2_plugin.TeamcityReport` | دالة |
| `تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_أضف_خيارات` | `teamcity.flake8_v2_plugin.TeamcityReport.add_options` | دالة |
| `تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_بارس_خيارات` | `teamcity.flake8_v2_plugin.TeamcityReport.parse_options` | دالة |
| `تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_جلب_ملف_ريسولتس` | `teamcity.flake8_v2_plugin.TeamcityReport.get_file_results` | دالة |
| `تيمسيتي_فلاك_8_ف_2_بلوجين_تيمسيتي_ريبورت_ضبط_خيار_رد_نداء` | `teamcity.flake8_v2_plugin.TeamcityReport.set_option_callback` | دالة |
| `تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت` | `teamcity.flake8_v3_plugin.TeamcityReport` | دالة |
| `تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_أضف_خيارات` | `teamcity.flake8_v3_plugin.TeamcityReport.add_options` | دالة |
| `تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_بارس_خيارات` | `teamcity.flake8_v3_plugin.TeamcityReport.parse_options` | دالة |
| `تيمسيتي_فلاك_8_ف_3_بلوجين_تيمسيتي_ريبورت_فورمات` | `teamcity.flake8_v3_plugin.TeamcityReport.format` | دالة |
| `تيمسيتي_كومون_إلى_ونيكود` | `teamcity.common.to_unicode` | دالة |
| `تيمسيتي_كومون_جلب_استثناء_ميساج` | `teamcity.common.get_exception_message` | دالة |
| `تيمسيتي_كومون_جلب_اوتبوت_ينكودينج` | `teamcity.common.get_output_encoding` | دالة |
| `تيمسيتي_كومون_جلب_كلاس_فولنام` | `teamcity.common.get_class_fullname` | دالة |
| `تيمسيتي_كومون_حد_اوتبوت` | `teamcity.common.limit_output` | دالة |
| `تيمسيتي_كومون_فرّغ_تيست_ستداوت` | `teamcity.common.dump_test_stdout` | دالة |
| `تيمسيتي_كومون_فرّغ_تيست_ستدير` | `teamcity.common.dump_test_stderr` | دالة |
| `تيمسيتي_كومون_فلوشينج_نص_IO` | `teamcity.common.FlushingStringIO` | دالة |
| `تيمسيتي_كومون_فلوشينج_نص_IO_اكتب` | `teamcity.common.FlushingStringIO.write` | دالة |
| `تيمسيتي_كومون_فلوشينج_نص_IO_فلوش` | `teamcity.common.FlushingStringIO.flush` | دالة |
| `تيمسيتي_كومون_قسّم_اوتبوت` | `teamcity.common.split_output` | دالة |
| `تيمسيتي_كومون_كونفيرت_خطأ_إلى_نص` | `teamcity.common.convert_error_to_string` | دالة |
| `تيمسيتي_كومون_هل_نص` | `teamcity.common.is_string` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_بروجريس` | `teamcity.context_managers.progress` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_بلوك` | `teamcity.context_managers.block` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_تيست` | `teamcity.context_managers.test` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_تيست_سويت` | `teamcity.context_managers.testSuite` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_سيرفيك_ميساجيس_ديسابليد` | `teamcity.context_managers.serviceMessagesDisabled` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_سيرفيك_ميساجيس_ينابليد` | `teamcity.context_managers.serviceMessagesEnabled` | دالة |
| `تيمسيتي_كونتيكست_ماناجيرس_كومبيلاتيون` | `teamcity.context_managers.compilation` | دالة |
| `تيمسيتي_ميساجيس_إعادة_محاولة_عند_يجين` | `teamcity.messages.retry_on_EAGAIN` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس` | `teamcity.messages.TeamcityServiceMessages` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس` | `teamcity.messages.TeamcityServiceMessages.progress` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_بدء` | `teamcity.messages.TeamcityServiceMessages.progressStart` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_فينيش` | `teamcity.messages.TeamcityServiceMessages.progressFinish` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بروجريس_ميساج` | `teamcity.messages.TeamcityServiceMessages.progressMessage` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك` | `teamcity.messages.TeamcityServiceMessages.block` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك_كلوسيد` | `teamcity.messages.TeamcityServiceMessages.blockClosed` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بلوك_وبينيد` | `teamcity.messages.TeamcityServiceMessages.blockOpened` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بوبليش_ارتيفاكتس` | `teamcity.messages.TeamcityServiceMessages.publishArtifacts` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_بروبليم` | `teamcity.messages.TeamcityServiceMessages.buildProblem` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتوس` | `teamcity.messages.TeamcityServiceMessages.buildStatus` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_أسطر_كوفيريد` | `teamcity.messages.TeamcityServiceMessages.buildStatisticLinesCovered` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_أسطر_ونكوفيريد` | `teamcity.messages.TeamcityServiceMessages.buildStatisticLinesUncovered` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_بويلد_ستاتيستيك_إجمالي_أسطر` | `teamcity.messages.TeamcityServiceMessages.buildStatisticTotalLines` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست` | `teamcity.messages.TeamcityServiceMessages.test` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستارتيد` | `teamcity.messages.TeamcityServiceMessages.testStarted` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستد_اوت` | `teamcity.messages.TeamcityServiceMessages.testStdOut` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_ستد_ير` | `teamcity.messages.TeamcityServiceMessages.testStdErr` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت` | `teamcity.messages.TeamcityServiceMessages.testSuite` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت_ستارتيد` | `teamcity.messages.TeamcityServiceMessages.testSuiteStarted` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_سويت_فينيشيد` | `teamcity.messages.TeamcityServiceMessages.testSuiteFinished` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_عدد` | `teamcity.messages.TeamcityServiceMessages.testCount` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_فيليد` | `teamcity.messages.TeamcityServiceMessages.testFailed` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_فينيشيد` | `teamcity.messages.TeamcityServiceMessages.testFinished` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_تيست_يجنوريد` | `teamcity.messages.TeamcityServiceMessages.testIgnored` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ديسابل_سيرفيك_ميساجيس` | `teamcity.messages.TeamcityServiceMessages.disableServiceMessages` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ديكود` | `teamcity.messages.TeamcityServiceMessages.decode` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سوب_تيست_بلوك_وبينيد` | `teamcity.messages.TeamcityServiceMessages.subTestBlockOpened` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سيرفيك_ميساجيس_ديسابليد` | `teamcity.messages.TeamcityServiceMessages.serviceMessagesDisabled` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_سيرفيك_ميساجيس_ينابليد` | `teamcity.messages.TeamcityServiceMessages.serviceMessagesEnabled` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ضبط_باراميتير` | `teamcity.messages.TeamcityServiceMessages.setParameter` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كوستوم_ميساج` | `teamcity.messages.TeamcityServiceMessages.customMessage` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون` | `teamcity.messages.TeamcityServiceMessages.compilation` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون_ستارتيد` | `teamcity.messages.TeamcityServiceMessages.compilationStarted` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_كومبيلاتيون_فينيشيد` | `teamcity.messages.TeamcityServiceMessages.compilationFinished` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ميساج` | `teamcity.messages.TeamcityServiceMessages.message` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_يسكاب_قيمة` | `teamcity.messages.TeamcityServiceMessages.escapeValue` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_يمبورت_بيانات` | `teamcity.messages.TeamcityServiceMessages.importData` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ينابل_سيرفيك_ميساجيس` | `teamcity.messages.TeamcityServiceMessages.enableServiceMessages` | دالة |
| `تيمسيتي_ميساجيس_تيمسيتي_سيرفيك_ميساجيس_ينكود` | `teamcity.messages.TeamcityServiceMessages.encode` | دالة |
| `تيمسيتي_ميساجيس_يسكاب_قيمة` | `teamcity.messages.escape_value` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت` | `teamcity.nose_report.TeamcityReport` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_خطأ` | `teamcity.nose_report.TeamcityReport.addError` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_سوكسيس` | `teamcity.nose_report.TeamcityReport.addSuccess` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_أضف_فيلور` | `teamcity.nose_report.TeamcityReport.addFailure` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بدء_تيست` | `teamcity.nose_report.TeamcityReport.startTest` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بريبار_تيست_رونير` | `teamcity.nose_report.TeamcityReport.prepareTestRunner` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_بريبار_تيست_لودير` | `teamcity.nose_report.TeamcityReport.prepareTestLoader` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_جلب_تيست_يد` | `teamcity.nose_report.TeamcityReport.get_test_id` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_خيارات` | `teamcity.nose_report.TeamcityReport.options` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_ستارتيد` | `teamcity.nose_report.TeamcityReport.report_started` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_فيل` | `teamcity.nose_report.TeamcityReport.report_fail` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_ريبورت_فينيش` | `teamcity.nose_report.TeamcityReport.report_finish` | دالة |
| `تيمسيتي_نوس_ريبورت_تيمسيتي_ريبورت_كونفيجور` | `teamcity.nose_report.TeamcityReport.configure` | دالة |
| `تيمسيتي_هل_رونينج_وندير_تيمسيتي` | `teamcity.is_running_under_teamcity` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_رونير` | `teamcity.unittestpy.TeamcityTestRunner` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_رونير_شغّل` | `teamcity.unittestpy.TeamcityTestRunner.run` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة` | `teamcity.unittestpy.TeamcityTestResult` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_خطأ` | `teamcity.unittestpy.TeamcityTestResult.addError` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سكيب` | `teamcity.unittestpy.TeamcityTestResult.addSkip` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوب_تيست` | `teamcity.unittestpy.TeamcityTestResult.addSubTest` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوبتيست_فيلور` | `teamcity.unittestpy.TeamcityTestResult.add_subtest_failure` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_سوكسيس` | `teamcity.unittestpy.TeamcityTestResult.addSuccess` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_فيلور` | `teamcity.unittestpy.TeamcityTestResult.addFailure` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_ونيكسبيكتيد_سوكسيس` | `teamcity.unittestpy.TeamcityTestResult.addUnexpectedSuccess` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_أضف_يكسبيكتيد_فيلور` | `teamcity.unittestpy.TeamcityTestResult.addExpectedFailure` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_إيقاف_تيست` | `teamcity.unittestpy.TeamcityTestResult.stopTest` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_بدء_تيست` | `teamcity.unittestpy.TeamcityTestResult.startTest` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_برينت_يرورس` | `teamcity.unittestpy.TeamcityTestResult.printErrors` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_تيست_يد_ويث_ديسكريبتيون` | `teamcity.unittestpy.TeamcityTestResult.get_test_id_with_description` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_سوبتيست_بلوك_يد` | `teamcity.unittestpy.TeamcityTestResult.get_subtest_block_id` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_جلب_سوبتيست_فيلور` | `teamcity.unittestpy.TeamcityTestResult.get_subtest_failure` | دالة |
| `تيمسيتي_ونيتيستبي_تيمسيتي_تيست_نتيجة_ريبورت_فيل` | `teamcity.unittestpy.TeamcityTestResult.report_fail` | دالة |
| `تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_NOT_EQ_SEP` | `teamcity.diff_tools.EqualsAssertionError.NOT_EQ_SEP` | ثابت |
| `تيمسيتي_ديف_تولس_يكوالس_اسيرتيون_خطأ_ميساج_SEP` | `teamcity.diff_tools.EqualsAssertionError.MESSAGE_SEP` | ثابت |
| `تيمسيتي_كومون_PY2` | `teamcity.common.PY2` | ثابت |
| `تيمسيتي_نوس_ريبورت_كونتيكست_SUITE_FQN` | `teamcity.nose_report.CONTEXT_SUITE_FQN` | ثابت |
