import logging
from copy import copy

__all__ = ["mastoBot", "configManager"]


class _SourceFormatter(logging.Formatter):
    def formatMessage(self, record):
        # Pad the whole source without modifying records shared with other handlers.
        local = copy(record)
        local.source = f"{record.module}.{record.funcName}"
        return super().formatMessage(local)


formatter = _SourceFormatter(
    "%(asctime)-25s - [%(levelname)s] - %(source)-39s - %(message)-50s"
)
console_logger = logging.StreamHandler()
console_logger.setFormatter(formatter)
logging.basicConfig(level=logging.INFO, handlers=[console_logger])

# File logger
file_logger = logging.FileHandler("app.log", "w")
file_logger.setLevel(logging.INFO)
file_logger.setFormatter(formatter)

# Get the root logger
root_logger = logging.getLogger()
root_logger.addHandler(file_logger)
