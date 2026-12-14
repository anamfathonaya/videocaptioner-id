"""CLI internationalization (English and Indonesian)."""

from __future__ import annotations

import os
from typing import Iterable, Optional

SUPPORTED_LANGS = ("en", "id")

_current_lang: Optional[str] = None


def normalize_lang(value: Optional[str]) -> Optional[str]:
    """Normalize a language tag or locale string to 'en' or 'id' (or None for auto/unknown)."""
    if not value:
        return None
    val = value.strip().lower().split(".")[0].replace("-", "_")
    if val in ("auto", ""):
        return None
    if val == "id" or val.startswith("id_") or val in ("indonesian", "bahasa_indonesia"):
        return "id"
    if val == "en" or val.startswith("en_") or val == "english":
        return "en"
    return None


def _extract_cli_lang_arg(argv: Optional[Iterable[str]]) -> Optional[str]:
    if argv is None:
        return None
    args = list(argv)
    for i, token in enumerate(args):
        if token == "--lang" and i + 1 < len(args):
            return args[i + 1]
        if token.startswith("--lang="):
            return token.split("=", 1)[1]
    return None


def _detect_system_lang() -> str:
    for env_key in ("LC_ALL", "LC_MESSAGES", "LANG"):
        norm = normalize_lang(os.environ.get(env_key))
        if norm:
            return norm
    return "en"


def resolve_cli_lang(
    argv: Optional[Iterable[str]] = None,
    config_lang: Optional[str] = None,
) -> str:
    """Resolve CLI language from --lang, env var, config, or system locale."""
    from_arg = normalize_lang(_extract_cli_lang_arg(argv))
    if from_arg:
        return from_arg

    from_env = normalize_lang(os.environ.get("VIDEOCAPTIONER_LANG"))
    if from_env:
        return from_env

    from_cfg = normalize_lang(config_lang)
    if from_cfg:
        return from_cfg

    return _detect_system_lang()


def set_cli_lang(lang: Optional[str]) -> str:
    """Set active CLI language ('en' or 'id')."""
    global _current_lang
    norm = normalize_lang(lang)
    _current_lang = norm or _detect_system_lang()
    return _current_lang


def get_cli_lang() -> str:
    """Get active CLI language ('en' or 'id')."""
    if _current_lang is not None:
        return _current_lang
    return resolve_cli_lang()


ID_MESSAGES: dict[str, str] = {
    # output.py
    "Error": "Kesalahan",
    "Warning": "Peringatan",
    "Operation failed (internal error)": "Operasi gagal (kesalahan internal)",
    "{what} is not configured": "{what} belum dikonfigurasi",
    "Fix with any of:": "Perbaiki dengan salah satu cara berikut:",
    # main.py top-level & common
    "AI-powered video captioning — transcribe speech, optimize and translate subtitles, then burn them into video with customizable styles (ASS or rounded background).": (
        "Pembuatan subtitle video bertenaga AI — transkripsi ucapan, optimasi dan terjemahan subtitle, "
        "lalu tanamkan ke video dengan gaya kustom (ASS atau latar membulat)."
    ),
    "Run 'videocaptioner <command> --help' for details on each command.": (
        "Jalankan 'videocaptioner <perintah> --help' untuk detail setiap perintah."
    ),
    "LLM options": "Opsi LLM",
    "LLM API key (or set OPENAI_API_KEY env var)": "API key LLM (atau atur variabel env OPENAI_API_KEY)",
    "LLM API base URL (or set OPENAI_BASE_URL env var)": "URL dasar API LLM (atau atur variabel env OPENAI_BASE_URL)",
    "LLM model name (e.g. gpt-4o-mini)": "Nama model LLM (mis. gpt-4o-mini)",
    "Output options": "Opsi Output",
    "Output file or directory path": "Jalur file atau direktori output",
    "Output subtitle format (default: srt)": "Format file subtitle output (default: srt)",
    "Subtitle style (--subtitle-mode hard only)": "Gaya subtitle (hanya untuk --subtitle-mode hard)",
    "Style options only take effect with hard subtitles. Soft subtitles are rendered by the video player.\nUse 'videocaptioner style' to see available presets.": (
        "Opsi gaya hanya berlaku untuk hard subtitle. Soft subtitle dirender oleh pemutar video.\n"
        "Gunakan 'videocaptioner style' untuk melihat preset yang tersedia."
    ),
    "Rendering mode (default: ass)\n  ass:     Traditional subtitle with outline/shadow (supports presets)\n  rounded: Modern rounded background boxes (customizable colors/size)": (
        "Mode rendering (default: ass)\n"
        "  ass:     Subtitle tradisional dengan garis tepi/bayangan (mendukung preset)\n"
        "  rounded: Kotak latar membulat modern (warna/ukuran dapat disesuaikan)"
    ),
    "Style preset name (default: default). Run 'videocaptioner style' to see options": (
        "Nama preset gaya (default: default). Jalankan 'videocaptioner style' untuk melihat opsi"
    ),
    "Inline JSON to override style fields, e.g. '{\"outline_color\": \"#ff0000\", \"font_size\": 48}'. Run 'videocaptioner style' to see available fields.": (
        "JSON inline untuk menimpa field gaya, mis. '{\"outline_color\": \"#ff0000\", \"font_size\": 48}'. Jalankan 'videocaptioner style' untuk melihat daftar field."
    ),
    "Custom font file (.ttf/.otf), overrides style font": "File font kustom (.ttf/.otf), menimpa font preset",
    "Path to config file": "Jalur ke file konfigurasi",
    "CLI interface language: auto, en, id (or set VIDEOCAPTIONER_LANG)": (
        "Bahasa antarmuka CLI: auto, en, id (atau atur VIDEOCAPTIONER_LANG)"
    ),
    "Verbose output": "Output detail (verbose)",
    "Quiet mode (only output result path)": "Mode senyap (hanya mencetak jalur hasil)",
    # Subcommands help & descriptions
    "Transcribe audio/video to subtitles": "Transkripsi audio/video menjadi subtitle",
    "Convert audio or video files to subtitle files using ASR (Automatic Speech Recognition).": (
        "Ubah file audio atau video menjadi file subtitle menggunakan ASR (Automatic Speech Recognition)."
    ),
    "Audio or video file path": "Jalur file audio atau video",
    "ASR options": "Opsi ASR",
    "ASR engine (default: bijian). bijian/jianying: free, no setup, Chinese & English only. For other languages use whisper-api or whisper-cpp": (
        "Mesin ASR (default: bijian). bijian/jianying: gratis tanpa setup, hanya Mandarin & Inggris. Untuk bahasa lain gunakan whisper-api atau whisper-cpp"
    ),
    "Source language as ISO 639-1 code, or 'auto' (default: auto)": (
        "Bahasa sumber dalam kode ISO 639-1, atau 'auto' (default: auto)"
    ),
    "Include word-level timestamps (for subtitle splitting)": "Sertakan stempel waktu per kata (untuk pemisahan subtitle)",
    "Whisper API key (for --asr whisper-api)": "API key Whisper (untuk --asr whisper-api)",
    "Whisper API base URL": "URL dasar Whisper API",
    "Model name for whisper-api (default: whisper-1) or whisper-cpp (default: large-v2)": (
        "Nama model untuk whisper-api (default: whisper-1) atau whisper-cpp (default: large-v2)"
    ),
    "Launch the desktop app": "Buka aplikasi desktop",
    "Launch the VideoCaptioner desktop app.": "Jalankan aplikasi desktop VideoCaptioner.",
    "Optimize and/or translate subtitles": "Optimalkan dan/atau terjemahkan subtitle",
    "Process subtitle files with up to 3 steps:\n  1. Split — Re-segment subtitles by semantic boundaries (LLM)\n  2. Optimize — Fix ASR errors, punctuation, formatting (LLM)\n  3. Translate — Translate to another language (LLM, Bing, or Google)\n\nBy default, optimize and split are enabled, translation is disabled.\nUse --translator or --target-language to enable translation.\nBing and Google translators are free, LLM requires an API key.": (
        "Proses file subtitle hingga 3 tahap:\n"
        "  1. Split — Pisahkan ulang subtitle berdasarkan batas semantik (LLM)\n"
        "  2. Optimize — Perbaiki kesalahan ASR, tanda baca, dan format (LLM)\n"
        "  3. Translate — Terjemahkan ke bahasa lain (LLM, Bing, atau Google)\n\n"
        "Secara default, optimasi dan pemisahan aktif, terjemahan nonaktif.\n"
        "Gunakan --translator atau --target-language untuk mengaktifkan terjemahan.\n"
        "Penerjemah Bing dan Google gratis, LLM memerlukan API key."
    ),
    "Subtitle file path (.srt, .ass, .vtt)": "Jalur file subtitle (.srt, .ass, .vtt)",
    "Processing options": "Opsi Pemrosesan",
    "Skip LLM subtitle optimization": "Lewati optimasi subtitle LLM",
    "Skip translation": "Lewati terjemahan",
    "Skip subtitle re-segmentation": "Lewati pemisahan ulang subtitle",
    "Translation options": "Opsi Terjemahan",
    "Translation service (default: bing). bing and google are free": "Layanan terjemahan (default: bing). bing dan google gratis",
    "Target language as BCP 47 code, e.g. zh-Hans, en, ja (default: zh-Hans)": (
        "Bahasa target dalam kode BCP 47, mis. id, en, zh-Hans, ja (default: zh-Hans)"
    ),
    "Enable reflective translation (LLM only, higher quality)": "Aktifkan terjemahan reflektif (khusus LLM, kualitas lebih tinggi)",
    "Subtitle options": "Opsi Subtitle",
    "Max characters per line for CJK text (default: 18)": "Maks karakter per baris untuk teks CJK (default: 18)",
    "Max words per line for English text (default: 12)": "Maks kata per baris untuk teks Inggris/Latin (default: 12)",
    "Custom prompt for LLM optimization/translation": "Prompt kustom untuk optimasi/terjemahan LLM",
    "Number of concurrent threads (default: 4)": "Jumlah thread paralel (default: 4)",
    "Batch size for processing (default: 20)": "Ukuran batch pemrosesan (default: 20)",
    "Layout options": "Opsi Tata Letak",
    "Subtitle layout for bilingual output (default: target-above)": "Tata letak subtitle untuk output dwibahasa (default: target-above)",
    "Burn subtitles into video": "Tanam subtitle ke dalam video",
    "Combine a video file with a subtitle file — either as soft subtitles (embedded track) or hard subtitles (burned in).": (
        "Gabungkan file video dengan file subtitle — baik sebagai soft subtitle (trek terpisah) maupun hard subtitle (ditanam permanen)."
    ),
    "Input video file path": "Jalur file video input",
    "Required": "Wajib",
    "Subtitle file path (.srt, .ass)": "Jalur file subtitle (.srt, .ass)",
    "Synthesis options": "Opsi Sintesis",
    "Subtitle embedding mode (default: soft)\n  soft: Embedded as a selectable subtitle track\n  hard: Burned into video frames permanently": (
        "Mode penyematan subtitle (default: soft)\n"
        "  soft: Disematkan sebagai trek subtitle yang bisa dipilih\n"
        "  hard: Ditanam permanen ke dalam frame video"
    ),
    "Video quality (default: medium)\n  ultra:  CRF 18, slow preset — best quality, largest file\n  high:   CRF 23, medium preset\n  medium: CRF 28, medium preset — balanced\n  low:    CRF 32, fast preset — smallest file": (
        "Kualitas video (default: medium)\n"
        "  ultra:  CRF 18, preset slow — kualitas terbaik, ukuran terbesar\n"
        "  high:   CRF 23, preset medium\n"
        "  medium: CRF 28, preset medium — seimbang\n"
        "  low:    CRF 32, preset fast — ukuran terkecil"
    ),
    "Output video file path": "Jalur file video output",
    "Generate dubbed audio or video from subtitles": "Buat audio atau video sulih suara (dubbing) dari subtitle",
    "Generate a timed dubbing track from SRT/ASS/VTT/JSON subtitles. Speaker labels may be embedded as '[Alice] text' or 'Alice: text'.": (
        "Buat trek sulih suara selaras waktu dari subtitle SRT/ASS/VTT/JSON. Label pembicara dapat ditulis sebagai '[Alice] teks' atau 'Alice: teks'."
    ),
    "Subtitle file path (.srt, .ass, .vtt, .json)": "Jalur file subtitle (.srt, .ass, .vtt, .json)",
    "Optional video file to mux with dubbed audio": "File video opsional untuk digabungkan dengan audio dubbing",
    "Output audio/video path": "Jalur audio/video output",
    "Output dubbed audio path": "Jalur audio dubbing output",
    "Dubbing options": "Opsi Dubbing",
    "Voice preset": "Preset suara",
    "TTS API key for SiliconFlow/Gemini. Edge does not need one": "API key TTS untuk SiliconFlow/Gemini. Edge tidak membutuhkannya",
    "Default voice, e.g. anna, Kore, xiaoxiao": "Suara default, mis. anna, Kore, xiaoxiao",
    "Subtitle line to speak for bilingual subtitles": "Baris subtitle yang dibacakan untuk subtitle dwibahasa",
    "Timing strategy": "Strategi penyesuaian waktu",
    "Shorten lines that are too long for their subtitle slot": "Persingkat kalimat yang terlalu panjang untuk slot waktunya",
    "How to handle original video audio": "Cara menangani audio asli video",
    "Speaker options": "Opsi Pembicara",
    "Map subtitle speaker to a voice; repeatable": "Petakan pembicara subtitle ke suara; dapat diulang",
    "Map speaker to SiliconFlow clone reference audio and exact transcript; repeatable": "Petakan pembicara ke audio referensi kloning SiliconFlow dan transkripnya; dapat diulang",
    "Default speaker clone reference audio": "Audio referensi kloning pembicara default",
    "Exact transcript for --clone-audio": "Transkrip persis untuk --clone-audio",
    "Full pipeline: transcribe → optimize → translate → synthesize": "Alur lengkap: transkripsi → optimasi → terjemahan → sintesis",
    "Run the complete captioning pipeline on a video or audio file. Equivalent to running transcribe, subtitle, and synthesize in sequence.": (
        "Jalankan alur pembuatan subtitle lengkap pada file video atau audio. Setara dengan menjalankan transcribe, subtitle, dan synthesize secara berurutan."
    ),
    "Video or audio file path": "Jalur file video atau audio",
    "Pipeline options": "Opsi Alur Kerja",
    "Skip AI subtitle polish": "Lewati penyempurnaan subtitle AI",
    "Skip video synthesis (output subtitles only)": "Lewati sintesis video (keluarkan subtitle saja)",
    "Generate dubbed audio/video after subtitle processing": "Buat audio/video sulih suara setelah pemrosesan subtitle",
    "Output only the dubbed result, skipping subtitle burn/embedding": "Keluarkan hasil dubbing saja tanpa menanam subtitle",
    "ASR engine (default: bijian)": "Mesin ASR (default: bijian)",
    "Target language BCP 47 code": "Kode bahasa target BCP 47",
    "Reflective translation (LLM only)": "Terjemahan reflektif (khusus LLM)",
    "Video quality (default: medium)": "Kualitas video (default: medium)",
    "Subtitle mode (default: soft)": "Mode subtitle (default: soft)",
    "Subtitle layout (default: target-above)": "Tata letak subtitle (default: target-above)",
    "Dubbing voice preset": "Preset suara dubbing",
    "Dubbing TTS API key for SiliconFlow/Gemini": "API key TTS dubbing untuk SiliconFlow/Gemini",
    "Default dubbing voice": "Suara dubbing default",
    "Dubbing timing strategy": "Strategi waktu dubbing",
    "List subtitle style presets": "Tampilkan daftar preset gaya subtitle",
    "Show all available subtitle style presets with their configurations.\n\nTwo rendering modes are supported:\n  ass:     Traditional subtitle with outline/shadow\n  rounded: Modern rounded background boxes\n\nUse --style <name> in synthesize/process to apply a preset.\nUse --style-override '{...}' to customize fields inline.": (
        "Tampilkan semua preset gaya subtitle beserta konfigurasinya.\n\n"
        "Dua mode rendering didukung:\n"
        "  ass:     Subtitle tradisional dengan garis tepi/bayangan\n"
        "  rounded: Kotak latar membulat modern\n\n"
        "Gunakan --style <nama> pada synthesize/process untuk memakai preset.\n"
        "Gunakan --style-override '{...}' untuk menyesuaikan field secara langsung."
    ),
    "Download online video (YouTube, Bilibili, etc.)": "Unduh video online (YouTube, Bilibili, dll.)",
    "Download video from YouTube, Bilibili, and other sites supported by yt-dlp.": (
        "Unduh video dari YouTube, Bilibili, dan situs lain yang didukung yt-dlp."
    ),
    "Video URL": "URL Video",
    "Output directory (default: current directory)": "Direktori output (default: direktori saat ini)",
    "Manage configuration": "Kelola konfigurasi",
    "View, edit, and manage VideoCaptioner configuration.": "Lihat, ubah, dan kelola konfigurasi VideoCaptioner.",
    "Display current configuration": "Tampilkan konfigurasi saat ini",
    "Show config file path": "Tampilkan jalur file konfigurasi",
    "Create an onboarding config file": "Buat file konfigurasi awal",
    "Create a VideoCaptioner config file. By default this starts an interactive setup. Use --non-interactive for Agent/CI-friendly setup.": (
        "Buat file konfigurasi VideoCaptioner. Secara default memulai penyiapan interaktif. Gunakan --non-interactive untuk setup otomatis."
    ),
    "Write config without prompts": "Tulis konfigurasi tanpa tanya jawab",
    "Overwrite existing config file": "Timpa file konfigurasi yang sudah ada",
    "Print a commented template instead of writing": "Cetak template berkomentar tanpa menulis file",
    "Configuration profile": "Profil konfigurasi",
    "LLM API key": "API key LLM",
    "LLM API base URL": "URL dasar API LLM",
    "LLM model": "Model LLM",
    "Default ASR engine": "Mesin ASR default",
    "Default translation service": "Layanan terjemahan default",
    "Disable AI subtitle polish by default": "Nonaktifkan penyempurnaan subtitle AI secara default",
    "Disable subtitle re-segmentation by default": "Nonaktifkan pemisahan ulang subtitle secara default",
    "Original audio handling for dubbing": "Penanganan audio asli saat dubbing",
    "Open config file in $EDITOR": "Buka file konfigurasi di $EDITOR",
    "Set a configuration value": "Atur nilai konfigurasi",
    "Config key in dotted notation (e.g. llm.api_key)": "Kunci konfigurasi dengan notasi titik (mis. llm.api_key)",
    "Value to set": "Nilai yang akan diatur",
    "Get a configuration value": "Ambil nilai konfigurasi",
    "Config key in dotted notation": "Kunci konfigurasi dengan notasi titik",
    "Diagnose dependencies and configuration": "Diagnosis dependensi dan konfigurasi",
    "Check local tools, config, and common workflow readiness.": "Periksa alat lokal, konfigurasi, dan kesiapan alur kerja.",
    "Output machine-readable JSON": "Keluarkan hasil dalam format JSON",
    "Also perform lightweight provider API checks": "Lakukan juga pemeriksaan ringan API penyedia",
    "Config file not found: {path}, using defaults": "File konfigurasi tidak ditemukan: {path}, memakai nilai default",
    "GUI dependencies are not available: {exc}": "Dependensi GUI tidak tersedia: {exc}",
    "Install the official package with: pip install videocaptioner": "Pasang paket resmi dengan: pip install videocaptioner",
    "Interrupted.": "Dibatalkan.",
    # validators.py
    "Input is not a file: {path}": "Input bukan berupa file: {path}",
    "Unsupported file format: {ext}": "Format file tidak didukung: {ext}",
    "Supported audio: {formats}": "Audio didukung: {formats}",
    "Supported video: {formats}": "Video didukung: {formats}",
    "Unsupported subtitle format: {ext}": "Format subtitle tidak didukung: {ext}",
    "Supported formats: {formats}": "Format didukung: {formats}",
    "Input is an audio file ({ext}), not a video. Cannot burn subtitles into audio.": (
        "Input adalah file audio ({ext}), bukan video. Subtitle tidak dapat ditanam ke audio."
    ),
    "Use a video file (mp4, mkv, etc.) as input.": "Gunakan file video (mp4, mkv, dll.) sebagai input.",
    "Unsupported video format: {ext}": "Format video tidak didukung: {ext}",
    "Supported: {formats}": "Didukung: {formats}",
    "Unsupported output format: {ext}": "Format output tidak didukung: {ext}",
    "FFmpeg not found on PATH": "FFmpeg tidak ditemukan di PATH",
    "Install FFmpeg: https://ffmpeg.org/download.html": "Pasang FFmpeg: https://ffmpeg.org/download.html",
    "FasterWhisper not found on PATH": "FasterWhisper tidak ditemukan di PATH",
    "Download from the GUI (Settings > FasterWhisper), or install manually.": "Unduh melalui GUI (Pengaturan > FasterWhisper), atau pasang manual.",
    "WhisperCpp not found": "WhisperCpp tidak ditemukan",
    "Download from the GUI (Settings > WhisperCpp), or install manually.": "Unduh melalui GUI (Pengaturan > WhisperCpp), atau pasang manual.",
    "WhisperCpp not found on PATH": "WhisperCpp tidak ditemukan di PATH",
    "Unsupported dubbing provider: {provider}": "Penyedia dubbing tidak didukung: {provider}",
    "Supported providers: siliconflow, gemini, edge": "Penyedia didukung: siliconflow, gemini, edge",
    "dubbing.tts_workers must be at least 1": "dubbing.tts_workers minimal harus 1",
    "Unsupported dubbing timing: {timing}": "Strategi waktu dubbing tidak didukung: {timing}",
    "Supported timing values: balanced, strict, natural, none": "Nilai timing yang didukung: balanced, strict, natural, none",
    "Unsupported dubbing audio mode: {audio_mode}": "Mode audio dubbing tidak didukung: {audio_mode}",
    "Supported audio modes: replace, mix, duck": "Mode audio yang didukung: replace, mix, duck",
    # Commands
    "Input file not found: {path}": "File input tidak ditemukan: {path}",
    "ASR engine: {asr_engine}": "Mesin ASR: {asr_engine}",
    "Language: {language}": "Bahasa: {language}",
    "Transcribing [{asr_engine}]": "Mentranskripsi [{asr_engine}]",
    "Transcribing [{asr_engine}] {msg}": "Mentranskripsi [{asr_engine}] {msg}",
    "Converting input to WAV audio...": "Mengonversi input ke audio WAV...",
    "Input video has no audio track": "Video input tidak memiliki trek audio",
    "Failed to extract audio from video. Is FFmpeg installed?": "Gagal mengekstrak audio dari video. Apakah FFmpeg sudah terpasang?",
    "Transcription complete -> {output_path} ({n} segment{suffix})": "Transkripsi selesai -> {output_path} ({n} segmen)",
    "Unknown target language: {code}": "Bahasa target tidak dikenal: {code}",
    "Supported codes: {codes}": "Kode yang didukung: {codes}",
    "--no-translate conflicts with --translator/--target-language; translation will be skipped": (
        "--no-translate bentrok dengan --translator/--target-language; terjemahan dilewati"
    ),
    "--reflect only works with LLM translator, ignored for {service}": "--reflect hanya bekerja dengan penerjemah LLM, diabaikan untuk {service}",
    "--layout has no effect without translation (no bilingual output)": "--layout tidak berpengaruh tanpa terjemahan (tidak ada output dwibahasa)",
    "--prompt/--prompt-file only works with LLM optimizer/translator": "--prompt/--prompt-file hanya bekerja dengan pengoptimal/penerjemah LLM",
    "--thread-num must be at least 1": "--thread-num minimal harus 1",
    "--batch-size must be at least 1": "--batch-size minimal harus 1",
    "--max-cjk and --max-english must be at least 1": "--max-cjk dan --max-english minimal harus 1",
    "--format {out_fmt} ignored; output format determined by -o extension (.{ext})": (
        "--format {out_fmt} diabaikan; format output ditentukan oleh ekstensi -o (.{ext})"
    ),
    "Prompt file not found: {prompt_file}": "File prompt tidak ditemukan: {prompt_file}",
    "Optimize: {need_optimize}, Translate: {need_translate}": "Optimasi: {need_optimize}, Terjemahan: {need_translate}",
    "Translator: {translator_service}, Target: {target_lang_code}": "Penerjemah: {translator_service}, Target: {target_lang_code}",
    "Input file contains 0 subtitle segments: {input_path}": "File input berisi 0 segmen subtitle: {input_path}",
    "Processing subtitles": "Memproses subtitle",
    "Splitting subtitles...": "Memisahkan subtitle...",
    "Optimizing subtitles...": "Mengoptimalkan subtitle...",
    "Translating to {target_lang_code}...": "Menerjemahkan ke {target_lang_code}...",
    "Done -> {output_path} ({n} segment{suffix})": "Selesai -> {output_path} ({n} segmen)",
    "Done -> {output_path}": "Selesai -> {output_path}",
    "Font file not found: {font_file}": "File font tidak ditemukan: {font_file}",
    "--style-override must be a JSON object, e.g. '{\"font_size\": 48}'": "--style-override harus berupa objek JSON, mis. '{\"font_size\": 48}'",
    "Invalid --style-override JSON: {err}": "JSON --style-override tidak valid: {err}",
    "Style preset not found: '{style_name}'": "Preset gaya tidak ditemukan: '{style_name}'",
    "Available presets: {names}": "Preset yang tersedia: {names}",
    "Run 'videocaptioner style' to see all options": "Jalankan 'videocaptioner style' untuk melihat semua opsi",
    "'{name}' is an ASS preset. Switching to default rounded style.": "'{name}' adalah preset ASS. Beralih ke gaya rounded default.",
    "'{name}' is a rounded preset. Switching to default ASS style.": "'{name}' adalah preset rounded. Beralih ke gaya ASS default.",
    "Render mode: {render_mode}": "Mode render: {render_mode}",
    "Style config: {config_json}": "Konfigurasi gaya: {config_json}",
    "Video file not found: {video_path}": "File video tidak ditemukan: {video_path}",
    "Subtitle file not found: {subtitle_path}": "File subtitle tidak ditemukan: {subtitle_path}",
    "Style options are ignored in soft subtitle mode (player controls rendering)": (
        "Opsi gaya diabaikan pada mode soft subtitle (pemutar video mengatur tampilan)"
    ),
    "Output path is the same as input video. Use -o to specify a different output.": (
        "Jalur output sama dengan video input. Gunakan -o untuk menentukan file berbeda."
    ),
    "Mode: {mode}": "Mode: {mode}",
    "soft (embedded track)": "soft (trek tersemat)",
    "hard (burned in)": "hard (ditanam ke video)",
    "Quality: {quality} (CRF={crf}, preset={preset})": "Kualitas: {quality} (CRF={crf}, preset={preset})",
    "Synthesizing video [{subtitle_mode}]": "Mensintesis video [{subtitle_mode}]",
    "Encoding [{subtitle_mode}]": "Mengenkode [{subtitle_mode}]",
    "Style configuration error": "Kesalahan konfigurasi gaya",
    "URL input is not yet supported in the process pipeline": "Input URL belum didukung pada alur process",
    "Download first: videocaptioner download <url>": "Unduh terlebih dahulu: videocaptioner download <url>",
    "Then: videocaptioner process <downloaded_file>": "Lalu jalankan: videocaptioner process <file_hasil_unduhan>",
    "Audio file detected, skipping video synthesis": "File audio terdeteksi, melewati sintesis video",
    "Step {current}/{total}: Transcribing...": "Langkah {current}/{total}: Mentranskripsi...",
    "Step {current}/{total}: Processing subtitles...": "Langkah {current}/{total}: Memproses subtitle...",
    "Step {current}/{total}: Skipped (optimization and translation disabled)": (
        "Langkah {current}/{total}: Dilewati (optimasi dan terjemahan dinonaktifkan)"
    ),
    "Step {current}/{total}: Dubbing...": "Langkah {current}/{total}: Membuat dubbing...",
    "Step {current}/{total}: Synthesizing video...": "Langkah {current}/{total}: Mensintesis video...",
    "Step {current}/{total}: Skipped (synthesis disabled)": "Langkah {current}/{total}: Dilewati (sintesis dinonaktifkan)",
    "Pipeline complete!": "Seluruh alur selesai!",
    "yt-dlp is not available": "yt-dlp tidak tersedia",
    "Downloading {url}": "Mengunduh {url}",
    "Downloaded to {out_dir}/": "Berhasil diunduh ke {out_dir}/",
    # config_cmd.py
    "Usage: videocaptioner config <show|set|get|path|init|edit>": "Penggunaan: videocaptioner config <show|set|get|path|init|edit>",
    "File does not exist yet. Run 'videocaptioner config init' to create it.": (
        "File belum ada. Jalankan 'videocaptioner config init' untuk membuatnya."
    ),
    "Unknown config key: {key}": "Kunci konfigurasi tidak dikenal: {key}",
    "Run 'videocaptioner config show' to see available keys.": "Jalankan 'videocaptioner config show' untuk melihat kunci yang tersedia.",
    "'{key}' is a config section, not a single value. Use a full key like '{key}.<subkey>'": (
        "'{key}' adalah bagian konfigurasi, bukan satu nilai. Gunakan kunci lengkap seperti '{key}.<subkey>'"
    ),
    "Key not found: {key}": "Kunci tidak ditemukan: {key}",
    "Config file already exists: {path}": "File konfigurasi sudah ada: {path}",
    "Use 'videocaptioner config init --force' to overwrite it.": "Gunakan 'videocaptioner config init --force' untuk menimpanya.",
    "Use 'videocaptioner config edit' to modify the existing file.": "Gunakan 'videocaptioner config edit' untuk mengubah file yang ada.",
    "Non-interactive mode detected. Use 'videocaptioner config init --non-interactive'.": (
        "Mode non-interaktif terdeteksi. Gunakan 'videocaptioner config init --non-interactive'."
    ),
    "VideoCaptioner Onboarding": "Penyiapan Awal VideoCaptioner",
    "Press Enter to keep the shown default. API keys can be skipped and added later.": (
        "Tekan Enter untuk mempertahankan nilai default. API key dapat dilewati dan ditambahkan nanti."
    ),
    "Use --force to overwrite, or 'videocaptioner config edit' to modify it.": (
        "Gunakan --force untuk menimpa, atau 'videocaptioner config edit' untuk mengubahnya."
    ),
    "Configuration saved to {path}": "Konfigurasi disimpan ke {path}",
    "Run 'videocaptioner doctor' to check dependencies and missing keys.": (
        "Jalankan 'videocaptioner doctor' untuk memeriksa dependensi dan kunci yang kurang."
    ),
    "Created default config at {path}": "Konfigurasi default dibuat di {path}",
    # doctor.py
    "Required for audio extraction, timing fit, muxing, and hard subtitles.": (
        "Diperlukan untuk ekstraksi audio, penyesuaian waktu, muxing, dan hard subtitle."
    ),
    "Required for media duration checks.": "Diperlukan untuk memeriksa durasi media.",
    "Python {version} is unsupported": "Python {version} tidak didukung",
    "Use Python >=3.10,<3.13": "Gunakan Python >=3.10,<3.13",
    "{name} not found. {purpose}": "{name} tidak ditemukan. {purpose}",
    "Install {name} and make sure it is on PATH": "Pasang {name} dan pastikan tersedia di PATH",
    "{path} ({version}) may be old": "{path} ({version}) mungkin sudah usang",
    "Update yt-dlp if online downloads fail": "Perbarui yt-dlp jika unduhan online gagal",
    "embedded yt_dlp module": "modul yt_dlp tertanam",
    "yt-dlp not found. Required by videocaptioner download.": "yt-dlp tidak ditemukan. Diperlukan oleh videocaptioner download.",
    "Install yt-dlp and make sure it is on PATH": "Pasang yt-dlp dan pastikan tersedia di PATH",
    "Config file does not exist: {path}": "File konfigurasi belum ada: {path}",
    "Run 'videocaptioner config init' or set values with environment variables": (
        "Jalankan 'videocaptioner config init' atau atur nilai melalui variabel lingkungan"
    ),
    "Whisper API key is missing": "API key Whisper belum diisi",
    "whisper.cpp binary not found": "Biner whisper.cpp tidak ditemukan",
    "Install whisper.cpp or choose --asr bijian/whisper-api": "Pasang whisper.cpp atau pilih --asr bijian/whisper-api",
    "LLM API key is missing; AI polish/split/LLM translation will fail": (
        "API key LLM belum diisi; penyempurnaan AI/split/terjemahan LLM akan gagal"
    ),
    "LLM model is missing": "Model LLM belum diisi",
    "No dubbing preset configured": "Preset dubbing belum dikonfigurasi",
    "Dubbing TTS API key is missing": "API key TTS dubbing belum diisi",
    "Unsupported provider: {provider}": "Penyedia tidak didukung: {provider}",
    "Use siliconflow, gemini, or edge": "Gunakan siliconflow, gemini, atau edge",
    "Invalid timing: {timing}": "Timing tidak valid: {timing}",
    "Use balanced, strict, natural, or none": "Gunakan balanced, strict, natural, atau none",
    "Invalid audio mode: {audio_mode}": "Mode audio tidak valid: {audio_mode}",
    "Use replace, mix, or duck": "Gunakan replace, mix, atau duck",
    "ERROR Doctor found {errors} error(s) and {warnings} warning(s)": "ERROR Doctor menemukan {errors} kesalahan dan {warnings} peringatan",
    "WARN  Doctor found {warnings} warning(s)": "WARN  Doctor menemukan {warnings} peringatan",
    "OK    Doctor found no issues": "OK    Doctor tidak menemukan masalah",
    # style_cmd.py
    "No action specified. Use: videocaptioner style": "Tidak ada aksi yang ditentukan. Gunakan: videocaptioner style",
    "Unknown action: {action}": "Aksi tidak dikenal: {action}",
    "No styles found.": "Tidak ada gaya ditemukan.",
    "Style directory: {dir}": "Direktori gaya: {dir}",
    "Available subtitle styles:\n": "Gaya subtitle yang tersedia:\n",
    "Usage:": "Penggunaan:",
    "Custom style JSON fields:": "Field JSON gaya kustom:",
    "Note: Styles only apply to hard subtitles (--subtitle-mode hard).": (
        "Catatan: Gaya hanya berlaku untuk hard subtitle (--subtitle-mode hard)."
    ),
    "      Soft subtitles are rendered by the video player.": (
        "      Soft subtitle dirender oleh pemutar video."
    ),
}


def t(msg: str, **kwargs) -> str:
    """Translate a CLI message to the active language ('en' or 'id')."""
    lang = get_cli_lang()
    template = ID_MESSAGES.get(msg, msg) if lang == "id" else msg
    if kwargs:
        return template.format(**kwargs)
    return template
