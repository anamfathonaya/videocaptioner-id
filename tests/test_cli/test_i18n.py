"""Tests for CLI and GUI English / Indonesian localization."""

import pytest

from videocaptioner.cli import exit_codes as EXIT
from videocaptioner.cli.i18n import resolve_cli_lang, set_cli_lang, t
from videocaptioner.cli.main import main


class TestCliI18nResolution:
    def test_explicit_flag_overrides_env_and_config(self, monkeypatch):
        monkeypatch.setenv("VIDEOCAPTIONER_LANG", "en")
        assert resolve_cli_lang(["--lang", "id"], config_lang="en") == "id"
        assert resolve_cli_lang(["--lang=id"], config_lang="en") == "id"

    def test_env_overrides_config(self, monkeypatch):
        monkeypatch.setenv("VIDEOCAPTIONER_LANG", "id")
        assert resolve_cli_lang([], config_lang="en") == "id"

    def test_config_used_when_env_unset(self, monkeypatch):
        monkeypatch.delenv("VIDEOCAPTIONER_LANG", raising=False)
        assert resolve_cli_lang([], config_lang="id") == "id"

    def test_system_locale_fallback(self, monkeypatch):
        monkeypatch.delenv("VIDEOCAPTIONER_LANG", raising=False)
        monkeypatch.setenv("LC_ALL", "id_ID.UTF-8")
        assert resolve_cli_lang([], config_lang="auto") == "id"
        monkeypatch.setenv("LC_ALL", "en_US.UTF-8")
        assert resolve_cli_lang([], config_lang="auto") == "en"


class TestCliLocalizedOutput:
    def test_help_indonesian(self, capsys):
        with pytest.raises(SystemExit) as exc:
            main(["--lang", "id", "--help"])
        assert exc.value.code == 0
        out = capsys.readouterr().out
        assert "Transkripsi audio/video menjadi subtitle" in out
        assert "Kelola konfigurasi" in out
        assert "Bahasa antarmuka CLI" in out

    def test_help_english(self, capsys):
        with pytest.raises(SystemExit) as exc:
            main(["--lang", "en", "--help"])
        assert exc.value.code == 0
        out = capsys.readouterr().out
        assert "Transcribe audio/video to subtitles" in out
        assert "Manage configuration" in out

    def test_subcommand_help_indonesian(self, capsys):
        with pytest.raises(SystemExit) as exc:
            main(["subtitle", "--lang", "id", "--help"])
        assert exc.value.code == 0
        out = capsys.readouterr().out
        assert "Opsi Terjemahan" in out
        assert "Opsi Tata Letak" in out

    def test_file_not_found_indonesian_and_english(self, capsys):
        code_id = main(["transcribe", "--lang", "id", "/nonexistent/video.mp4"])
        assert code_id == EXIT.FILE_NOT_FOUND
        err_id = capsys.readouterr().err
        assert "Kesalahan:" in err_id
        assert "File input tidak ditemukan" in err_id

        code_en = main(["transcribe", "--lang", "en", "/nonexistent/video.mp4"])
        assert code_en == EXIT.FILE_NOT_FOUND
        err_en = capsys.readouterr().err
        assert "Error:" in err_en
        assert "Input file not found" in err_en

    def test_doctor_indonesian(self, capsys):
        main(["doctor", "--lang", "id"])
        out = capsys.readouterr().out
        assert "Doctor " in out
        assert ("tidak menemukan masalah" in out) or ("menemukan" in out)

    def test_reset_cli_lang_after_tests(self):
        set_cli_lang("en")
        assert t("Error") == "Error"
