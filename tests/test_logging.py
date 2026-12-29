import subprocess
import sys
from pathlib import Path


def test_log_sources_align_in_console_and_file(tmp_path):
    # Importing the package configures the root logger and opens app.log.
    # Keep both side effects out of the test runner.
    package = Path(__file__).resolve().parents[1] / "mastoBot"
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import logging
import runpy
import sys

runpy.run_path(sys.argv[1])
for module, function in [("mastoBot", "reblogStatus"), ("main", "processMention")]:
    record = logging.LogRecord(
        module, logging.INFO, module + ".py", 1, "event %s", (function,), None, function
    )
    logging.getLogger().handle(record)
""",
            str(package / "__init__.py"),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    for output in (result.stderr, (tmp_path / "app.log").read_text()):
        reblog, mention = output.splitlines()
        assert "mastoBot.reblogStatus" in reblog
        assert "main.processMention" in mention
        assert reblog.index("event reblogStatus") == mention.index(
            "event processMention"
        )
