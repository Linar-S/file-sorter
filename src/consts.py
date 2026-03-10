# pylint:disable=too-few-public-methods
"""Модуль констант"""

# pylint:disable=too-few-public-methods
class FileType:
    """Поддерживаемые типы файлов"""

    IMAGE: str = "image"
    VIDEO: str = "video"
    AUDIO: str = "audio"
    DOCUMENT: str = "document"
    ARCHIVE: str = "archive"
    EXECUTABLE: str = "executable"  # исполняемые файлы
    TORRENT: str = "torrent"
    PRESENTATION: str = "presentation"
    SPREADSHEET: str = "spreadsheet"  # Таблицы
    SOURCE_CODE: str = "source_code"
    OTHER: str = "other"


# Словарь (ключ: значение) для перменных класса FileType
# Карта типов файлов и списка расширений
FILE_TYPE_EXTENSTIONS_MAPPING: dict[str, tuple[str, ...]] = {
    FileType.IMAGE: ("jpg", "jpeg", "png", "gif", "bmp", "svg", "jpif"),
    FileType.VIDEO: ("mp4", "avi", "mov", "mkv", "wmv", "mpeg"),
    FileType.AUDIO: ("mp3", "nav", "flac", "aac", "ogg"),
    FileType.DOCUMENT: ("pdf", "doc", "docx", "txt", "rtf", "odt"),
    FileType.ARCHIVE: ("zip", "rar", "7z", "tar", "gz"),
    FileType.EXECUTABLE: ("exe", "msi", "bat", "cmd"),
    FileType.TORRENT: ("torrent", "magnet"),
    FileType.PRESENTATION: ("ppt", "pptx", "odp"),
    FileType.SPREADSHEET: ("xls", "xlsx", "xlsm", "ods", "csv"),
    FileType.SOURCE_CODE: ("py", "js", "jsx", "ts", "html", "css"),
}
