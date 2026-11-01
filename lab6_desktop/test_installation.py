import os
import subprocess
import sys

import pytest


class TestInstallation:
    def test_python_version(self):
        version = sys.version_info
        print(f"\nPython: {version.major}.{version.minor}.{version.micro}")

        assert version.major == 3
        assert version.minor >= 8

    def test_pygame_available(self):
        try:
            import pygame

            print(f"\nPygame: {pygame.version.ver}")

            assert pygame.version.ver >= "2.0.0"
        except ImportError:
            pytest.skip("Pygame не установлен")

    def test_main_file_exists(self):
        possible_paths = [
            "snake_game.py",
            "src/snake_game.py",
            "game_model.py",
            "model/snake_game.py",
        ]
        found = any(os.path.exists(p) for p in possible_paths)

        assert found, (
            "Файл с моделью игры (snake_game.py) не найден"
        )

    def test_import_game(self):
        try:
            from snake_game import Game

            assert Game is not None
        except ImportError as e:
            pytest.fail(f"Ошибка импорта: {e}")

    def test_requirements_file(self):
        assert os.path.exists(
            "requirements.txt"
        ), "requirements.txt отсутствует"

        with open("requirements.txt", "r", encoding="utf-8") as f:
            content = f.read()

        assert len(content.strip()) > 0, "requirements.txt пуст"

    def test_pip_install_dry_run(self):
        if not (
            os.path.exists("setup.py")
            or os.path.exists("pyproject.toml")
        ):
            pytest.skip(
                "Нет setup.py или pyproject.toml для проверки pip install"
            )

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "--dry-run",
                "-e",
                ".",
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )
        print(f"\nPip вывод: {result.stdout[:200]}")

        assert result.returncode == 0, (
            f"Ошибка pip: {result.stderr[:200]}"
        )
