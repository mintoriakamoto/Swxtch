"""The package must import, and the command must start, without root."""

from pathlib import Path

from swxtch._paths import ensure_dir


def test_ensure_dir_creates_a_folder(tmp_path):
    target = tmp_path / "a" / "b"
    assert ensure_dir(target) is True
    assert target.is_dir()


def test_ensure_dir_does_not_raise_when_it_cannot_create(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("x")
    assert ensure_dir(blocker / "child") is False


def test_no_module_creates_the_log_folder_unguarded():
    package = Path(__file__).resolve().parent.parent / "swxtch"
    offenders = [
        f"{p.name}:{n}"
        for p in sorted(package.glob("*.py"))
        for n, line in enumerate(p.read_text().splitlines(), 1)
        if line.startswith("LOG_DIR.mkdir(") or line.startswith("CONFIG_DIR.mkdir(")
    ]
    assert offenders == []
