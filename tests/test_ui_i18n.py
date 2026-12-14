"""Tests for GUI English and Indonesian localization and enum roundtrips."""

import os
import re

import pytest
from PyQt5.QtCore import QLocale, QTranslator
from PyQt5.QtWidgets import QAbstractButton, QApplication, QComboBox, QLabel, QWidget

from videocaptioner.config import TRANSLATIONS_PATH
from videocaptioner.core.entities import (
    BatchTaskStatus,
    BatchTaskType,
    LLMServiceEnum,
    SubtitleLayoutEnum,
    SubtitleRenderModeEnum,
    TranscribeLanguageEnum,
    TranscribeModelEnum,
    TranslatorServiceEnum,
    VideoQualityEnum,
)
from videocaptioner.core.translate.types import TargetLanguage
from videocaptioner.ui.common.config import Language, LanguageSerializer
from videocaptioner.ui.common.i18n import parse_enum, tr_enum

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
ALLOWED_CJK_LABELS = {"简体中文", "繁體中文"}


@pytest.fixture(scope="module")
def qt_app():
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


def test_language_enum_and_serializer_roundtrip():
    serializer = LanguageSerializer()
    for lang in (Language.ENGLISH, Language.INDONESIAN, Language.CHINESE_SIMPLIFIED, Language.AUTO):
        serialized = serializer.serialize(lang)
        assert serializer.deserialize(serialized) == lang
    assert serializer.serialize(Language.INDONESIAN) == "id_ID"
    assert Language.INDONESIAN.value == QLocale(QLocale.Indonesian, QLocale.Indonesia)


@pytest.mark.parametrize(
    ("lang_code", "expected_quality", "expected_layout"),
    [
        ("en_US", "Medium", "Translation on Top"),
        ("id_ID", "Sedang", "Terjemahan di Atas"),
    ],
)
def test_enum_translations_and_gui_widgets_have_no_cjk_leaks(
    qt_app, lang_code, expected_quality, expected_layout
):
    translator = QTranslator()
    qm_path = TRANSLATIONS_PATH / f"VideoCaptioner_{lang_code}.qm"
    assert qm_path.exists(), f"Missing compiled translation: {qm_path}"
    assert translator.load(str(qm_path))
    qt_app.installTranslator(translator)

    try:
        assert tr_enum(VideoQualityEnum.MEDIUM) == expected_quality
        assert tr_enum(SubtitleLayoutEnum.TRANSLATE_ON_TOP) == expected_layout

        all_enums = [
            LLMServiceEnum,
            TranscribeModelEnum,
            TranslatorServiceEnum,
            SubtitleLayoutEnum,
            SubtitleRenderModeEnum,
            VideoQualityEnum,
            TranscribeLanguageEnum,
            BatchTaskType,
            BatchTaskStatus,
            TargetLanguage,
        ]
        for enum_cls in all_enums:
            for member in enum_cls:
                label = tr_enum(member)
                assert not CJK_RE.search(label), f"CJK left in {enum_cls.__name__}.{member.name}: {label}"
                assert parse_enum(enum_cls, label) == member

        from videocaptioner.ui.components.LanguageSettingDialog import LanguageSettingDialog
        from videocaptioner.ui.view.batch_process_interface import BatchProcessInterface
        from videocaptioner.ui.view.llm_logs_interface import LLMLogsInterface
        from videocaptioner.ui.view.setting_interface import SettingInterface
        from videocaptioner.ui.view.subtitle_interface import SubtitleInterface
        from videocaptioner.ui.view.subtitle_style_interface import SubtitleStyleInterface
        from videocaptioner.ui.view.transcription_interface import TranscriptionInterface
        from videocaptioner.ui.view.video_synthesis_interface import VideoSynthesisInterface

        setting_ui = SettingInterface()
        lang_items = [
            setting_ui.languageCard.comboBox.itemText(i)
            for i in range(setting_ui.languageCard.comboBox.count())
        ]
        assert "English" in lang_items
        assert "Bahasa Indonesia" in lang_items

        dialog_parent = QWidget()
        widgets = [
            setting_ui,
            BatchProcessInterface(),
            SubtitleInterface(),
            SubtitleStyleInterface(),
            VideoSynthesisInterface(),
            TranscriptionInterface(),
            LLMLogsInterface(),
            LanguageSettingDialog(TranscribeModelEnum.WHISPER_API, parent=dialog_parent),
        ]

        for widget in widgets:
            for lbl in widget.findChildren(QLabel):
                txt = lbl.text()
                assert not (CJK_RE.search(txt) and txt not in ALLOWED_CJK_LABELS), (
                    f"CJK QLabel in {type(widget).__name__} ({lang_code}): {txt}"
                )
            for btn in widget.findChildren(QAbstractButton):
                txt = btn.text()
                assert not (CJK_RE.search(txt) and txt not in ALLOWED_CJK_LABELS), (
                    f"CJK Button in {type(widget).__name__} ({lang_code}): {txt}"
                )
            for cb in widget.findChildren(QComboBox):
                for idx in range(cb.count()):
                    txt = cb.itemText(idx)
                    assert not (CJK_RE.search(txt) and txt not in ALLOWED_CJK_LABELS), (
                        f"CJK ComboBox item in {type(widget).__name__} ({lang_code}): {txt}"
                    )
    finally:
        qt_app.removeTranslator(translator)
