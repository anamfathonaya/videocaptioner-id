"""UI localization helpers for translating core enum labels via Qt QTranslator."""

from enum import Enum
from typing import Type, TypeVar

from PyQt5.QtCore import QT_TRANSLATE_NOOP, QCoreApplication

E = TypeVar("E", bound=Enum)

# Keep source strings discoverable by pylupdate5 under the "EnumLabel" context.
_ENUM_TRANSLATION_SOURCES = (
    # LLMServiceEnum
    QT_TRANSLATE_NOOP("EnumLabel", "OpenAI 兼容"),
    QT_TRANSLATE_NOOP("EnumLabel", "SiliconCloud"),
    QT_TRANSLATE_NOOP("EnumLabel", "DeepSeek"),
    QT_TRANSLATE_NOOP("EnumLabel", "Ollama"),
    QT_TRANSLATE_NOOP("EnumLabel", "LM Studio"),
    QT_TRANSLATE_NOOP("EnumLabel", "Gemini"),
    QT_TRANSLATE_NOOP("EnumLabel", "ChatGLM"),
    # TranscribeModelEnum
    QT_TRANSLATE_NOOP("EnumLabel", "B 接口"),
    QT_TRANSLATE_NOOP("EnumLabel", "J 接口"),
    QT_TRANSLATE_NOOP("EnumLabel", "Whisper [API] ✨"),
    QT_TRANSLATE_NOOP("EnumLabel", "FasterWhisper ✨"),
    QT_TRANSLATE_NOOP("EnumLabel", "WhisperCpp"),
    # TranslatorServiceEnum
    QT_TRANSLATE_NOOP("EnumLabel", "LLM 大模型翻译"),
    QT_TRANSLATE_NOOP("EnumLabel", "DeepLx 翻译"),
    QT_TRANSLATE_NOOP("EnumLabel", "微软翻译"),
    QT_TRANSLATE_NOOP("EnumLabel", "谷歌翻译"),
    # SubtitleLayoutEnum
    QT_TRANSLATE_NOOP("EnumLabel", "译文在上"),
    QT_TRANSLATE_NOOP("EnumLabel", "原文在上"),
    QT_TRANSLATE_NOOP("EnumLabel", "仅原文"),
    QT_TRANSLATE_NOOP("EnumLabel", "仅译文"),
    # SubtitleRenderModeEnum
    QT_TRANSLATE_NOOP("EnumLabel", "ASS 样式"),
    QT_TRANSLATE_NOOP("EnumLabel", "圆角背景"),
    # VideoQualityEnum
    QT_TRANSLATE_NOOP("EnumLabel", "极高质量"),
    QT_TRANSLATE_NOOP("EnumLabel", "高质量"),
    QT_TRANSLATE_NOOP("EnumLabel", "中等质量"),
    QT_TRANSLATE_NOOP("EnumLabel", "低质量"),
    # BatchTaskType
    QT_TRANSLATE_NOOP("EnumLabel", "批量转录"),
    QT_TRANSLATE_NOOP("EnumLabel", "批量字幕"),
    QT_TRANSLATE_NOOP("EnumLabel", "转录+字幕"),
    QT_TRANSLATE_NOOP("EnumLabel", "全流程处理"),
    # BatchTaskStatus
    QT_TRANSLATE_NOOP("EnumLabel", "等待中"),
    QT_TRANSLATE_NOOP("EnumLabel", "处理中"),
    QT_TRANSLATE_NOOP("EnumLabel", "已完成"),
    QT_TRANSLATE_NOOP("EnumLabel", "失败"),
    # TranscribeLanguageEnum (Chinese + English names)
    QT_TRANSLATE_NOOP("EnumLabel", "自动检测"),
    QT_TRANSLATE_NOOP("EnumLabel", "中文"),
    QT_TRANSLATE_NOOP("EnumLabel", "英语"),
    QT_TRANSLATE_NOOP("EnumLabel", "日本語"),
    QT_TRANSLATE_NOOP("EnumLabel", "韩语"),
    QT_TRANSLATE_NOOP("EnumLabel", "粤语"),
    QT_TRANSLATE_NOOP("EnumLabel", "法语"),
    QT_TRANSLATE_NOOP("EnumLabel", "德语"),
    QT_TRANSLATE_NOOP("EnumLabel", "西班牙语"),
    QT_TRANSLATE_NOOP("EnumLabel", "俄语"),
    QT_TRANSLATE_NOOP("EnumLabel", "葡萄牙语"),
    QT_TRANSLATE_NOOP("EnumLabel", "土耳其语"),
    QT_TRANSLATE_NOOP("EnumLabel", "Indonesian"),
    QT_TRANSLATE_NOOP("EnumLabel", "Malay"),
    QT_TRANSLATE_NOOP("EnumLabel", "Vietnamese"),
    QT_TRANSLATE_NOOP("EnumLabel", "Thai"),
    QT_TRANSLATE_NOOP("EnumLabel", "Arabic"),
    QT_TRANSLATE_NOOP("EnumLabel", "Hindi"),
    QT_TRANSLATE_NOOP("EnumLabel", "Italian"),
    QT_TRANSLATE_NOOP("EnumLabel", "Dutch"),
    QT_TRANSLATE_NOOP("EnumLabel", "Polish"),
    QT_TRANSLATE_NOOP("EnumLabel", "Swedish"),
    # TargetLanguage
    QT_TRANSLATE_NOOP("EnumLabel", "简体中文"),
    QT_TRANSLATE_NOOP("EnumLabel", "繁体中文"),
    QT_TRANSLATE_NOOP("EnumLabel", "英语(美国)"),
    QT_TRANSLATE_NOOP("EnumLabel", "英语(英国)"),
    QT_TRANSLATE_NOOP("EnumLabel", "泰语"),
    QT_TRANSLATE_NOOP("EnumLabel", "越南语"),
    QT_TRANSLATE_NOOP("EnumLabel", "印尼语"),
    QT_TRANSLATE_NOOP("EnumLabel", "马来语"),
    QT_TRANSLATE_NOOP("EnumLabel", "菲律宾语"),
    QT_TRANSLATE_NOOP("EnumLabel", "西班牙语(拉丁美洲)"),
    QT_TRANSLATE_NOOP("EnumLabel", "葡萄牙语(巴西)"),
    QT_TRANSLATE_NOOP("EnumLabel", "葡萄牙语(葡萄牙)"),
    QT_TRANSLATE_NOOP("EnumLabel", "意大利语"),
    QT_TRANSLATE_NOOP("EnumLabel", "荷兰语"),
    QT_TRANSLATE_NOOP("EnumLabel", "波兰语"),
    QT_TRANSLATE_NOOP("EnumLabel", "希腊语"),
    QT_TRANSLATE_NOOP("EnumLabel", "捷克语"),
    QT_TRANSLATE_NOOP("EnumLabel", "瑞典语"),
    QT_TRANSLATE_NOOP("EnumLabel", "丹麦语"),
    QT_TRANSLATE_NOOP("EnumLabel", "芬兰语"),
    QT_TRANSLATE_NOOP("EnumLabel", "挪威语"),
    QT_TRANSLATE_NOOP("EnumLabel", "匈牙利语"),
    QT_TRANSLATE_NOOP("EnumLabel", "罗马尼亚语"),
    QT_TRANSLATE_NOOP("EnumLabel", "保加利亚语"),
    QT_TRANSLATE_NOOP("EnumLabel", "乌克兰语"),
    QT_TRANSLATE_NOOP("EnumLabel", "阿拉伯语"),
    QT_TRANSLATE_NOOP("EnumLabel", "希伯来语"),
    QT_TRANSLATE_NOOP("EnumLabel", "波斯语"),
)


def tr_enum(member: Enum) -> str:
    """Return the localized display label for an enum member."""
    return QCoreApplication.translate("EnumLabel", str(member.value))


def parse_enum(enum_cls: Type[E], text: str) -> E:
    """Resolve either a canonical enum value or its localized display text to an enum member."""
    for member in enum_cls:
        if str(member.value) == text:
            return member
    for member in enum_cls:
        if tr_enum(member) == text:
            return member
    return enum_cls(text)
