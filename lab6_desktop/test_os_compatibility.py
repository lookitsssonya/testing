import os
import platform
import sys
import tempfile

import pytest


class TestOSCompatibility:
    def test_platform_detection(self):
        system = platform.system()
        print(f"\nОС: {system} {platform.release()}")
        print(f"Архитектура: {platform.machine()}")

        assert system in ["Windows", "Linux", "Darwin"]

    def test_python_version(self):
        print(f"\nPython: {sys.version}")

        assert sys.version_info >= (3, 8)

    def test_file_paths(self):
        current_file = os.path.abspath(__file__)

        assert os.path.exists(current_file)

    def test_unicode_support(self):
        test_strings = [
            "Змейка",
            "Игра «Змейка»",
            "Счёт: 100",
            "Snake Game",
        ]

        for s in test_strings:
            encoded = s.encode("utf-8")
            decoded = encoded.decode("utf-8")

            assert decoded == s

    def test_file_encoding(self):
        skip_dirs = {
            ".git",
            "__pycache__",
            ".pytest_cache",
            "venv",
            ".venv",
        }
        target_files = {
            "snake_game.py",
            "game_view.py",
            "game_controller.py",
            "main.py",
        }

        possible_files = []
        for root, dirs, files in os.walk("."):
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            for f in files:
                if f in target_files:
                    possible_files.append(os.path.join(root, f))

        if not possible_files:
            pytest.skip("Файлы исходного кода не найдены")

        for path in possible_files:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()

            assert len(content) > 0, f"Файл {path} пуст"

    def test_line_separator(self):
        assert os.linesep in ["\n", "\r\n"]

    def test_temp_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            assert os.path.exists(tmpdir)

    def test_environment_variables(self):
        assert "PATH" in os.environ or "Path" in os.environ
