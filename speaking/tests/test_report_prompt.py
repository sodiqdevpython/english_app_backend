"""Hisobot promptining saqlangan nusxasi (AISettings) yangilanishi: 0010_fairer_report_bands."""
import importlib

from django.apps import apps
from django.test import TestCase

from speaking import prompts
from speaking.models import AISettings

migration = importlib.import_module("speaking.migrations.0010_fairer_report_bands")


class ReportPromptMigrationTests(TestCase):
    def _saved(self, text):
        cfg = AISettings.load()
        cfg.report_system_prompt = text
        cfg.save()

    def test_new_installs_start_with_the_new_prompt(self):
        self.assertEqual(AISettings.load().report_system_prompt, prompts.DEFAULT_REPORT_SYSTEM_PROMPT)
        self.assertNotIn(migration.OLD_ANCHOR, prompts.DEFAULT_REPORT_SYSTEM_PROMPT)

    def test_the_old_saved_prompt_is_replaced(self):
        self._saved(f"You are an examiner. {migration.OLD_ANCHOR}; do not inflate bands to be kind.")
        migration.use_new_report_prompt(apps, None)
        self.assertEqual(AISettings.load().report_system_prompt, prompts.DEFAULT_REPORT_SYSTEM_PROMPT)

    def test_a_prompt_the_admin_wrote_is_left_alone(self):
        self._saved("My own examiner prompt.")
        migration.use_new_report_prompt(apps, None)
        self.assertEqual(AISettings.load().report_system_prompt, "My own examiner prompt.")
