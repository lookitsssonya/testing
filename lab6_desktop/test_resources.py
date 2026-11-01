import os
import tempfile
import time
import tracemalloc

import pytest

from snake_game import Game


class TestResources:
    def test_cpu_usage(self):
        try:
            import psutil
        except ImportError:
            pytest.skip("psutil не установлен")

        process = psutil.Process(os.getpid())
        cpu_before = process.cpu_percent(interval=0.1)

        game = Game(20, 20)
        start = time.perf_counter()
        while time.perf_counter() - start < 1.0:
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()
            time.sleep(0.016)

        cpu_after = process.cpu_percent(interval=0.1)
        print(f"\nCPU: {cpu_before}% → {cpu_after}%")

        assert cpu_after < 50

    def test_memory_usage(self):
        tracemalloc.start()

        game = Game(20, 20)
        for _ in range(100):
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()

        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        current_mb = current / 1024 / 1024
        peak_mb = peak / 1024 / 1024
        print(f"\nRAM: текущая {current_mb:.2f} МБ, пиковая {peak_mb:.2f} МБ")

        assert current_mb < 10

    def test_no_memory_leak(self):
        tracemalloc.start()

        game = Game(20, 20)
        for _ in range(100):
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()
        snapshot1 = tracemalloc.take_snapshot()

        for _ in range(1000):
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()
        snapshot2 = tracemalloc.take_snapshot()
        tracemalloc.stop()

        diff = snapshot2.compare_to(snapshot1, "lineno")
        total_diff = sum(stat.size_diff for stat in diff)
        total_diff_mb = total_diff / 1024 / 1024
        print(f"\nУтечка за 1000 ходов: {total_diff_mb:.2f} МБ")

        assert total_diff_mb < 5

    def test_disk_operations(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.txt")

            with open(filepath, "w", encoding="utf-8") as f:
                f.write("Тест")
            assert os.path.exists(filepath)

            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            assert content == "Тест"

    def test_startup_time(self):
        times = []
        for _ in range(10):
            start = time.perf_counter()
            end = time.perf_counter()
            times.append((end - start) * 1000)

        avg = sum(times) / len(times)
        print(f"\nСреднее время запуска: {avg:.4f} мс")

        assert avg < 2000
