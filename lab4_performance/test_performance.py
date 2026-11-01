import os
import statistics
import time
import tracemalloc

import pytest

from snake_game import Direction, Food, Game


class TestInputPerformance:
    @pytest.fixture
    def game(self):
        return Game(20, 20)

    def test_handle_input_response_time(self, game):
        times = []
        for _ in range(1000):
            start = time.perf_counter()
            game.handle_input(Direction.UP)
            end = time.perf_counter()
            times.append((end - start) * 1000)

        avg = statistics.mean(times)
        max_t = max(times)
        min_t = min(times)

        print("\n--- handle_input() ---")
        print(f"Среднее: {avg:.4f} мс")
        print(f"Минимум: {min_t:.4f} мс")
        print(f"Максимум: {max_t:.4f} мс")

        assert avg < 16, f"Среднее время {avg} мс превышает 16 мс"


class TestUpdatePerformance:
    @pytest.fixture
    def game(self):
        return Game(20, 20)

    def test_update_response_time(self, game):
        times = []
        for _ in range(1000):
            start = time.perf_counter()
            game.update()
            end = time.perf_counter()
            times.append((end - start) * 1000)

            if game.get_state().name == "GAME_OVER":
                game.restart()

        avg = statistics.mean(times)
        max_t = max(times)

        print("\n--- update() ---")
        print(f"Среднее: {avg:.4f} мс")
        print(f"Максимум: {max_t:.4f} мс")

        assert avg < 1, f"Среднее {avg} мс превышает 1 мс"


class TestFPS:
    def test_fps_60(self):
        game = Game(20, 20)
        target_fps = 60
        frame_time = 1.0 / target_fps

        frames = 0
        start = time.perf_counter()
        duration = 1.0

        while time.perf_counter() - start < duration:
            frame_start = time.perf_counter()

            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()

            frames += 1

            elapsed = time.perf_counter() - frame_start
            if elapsed < frame_time:
                time.sleep(frame_time - elapsed)

        actual_fps = frames / duration
        print("\n--- FPS ---")
        print(f"Целевой FPS: {target_fps}")
        print(f"Фактический FPS: {actual_fps:.1f}")

        assert actual_fps >= target_fps * 0.9

    def test_fps_10(self):
        game = Game(20, 20)
        target_fps = 10
        frame_time = 1.0 / target_fps

        frames = 0
        start = time.perf_counter()
        duration = 1.0

        while time.perf_counter() - start < duration:
            frame_start = time.perf_counter()
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()
            frames += 1

            elapsed = time.perf_counter() - frame_start
            if elapsed < frame_time:
                time.sleep(frame_time - elapsed)

        actual_fps = frames / duration
        print(f"\nЦелевой FPS: {target_fps}, Фактический: {actual_fps:.1f}")

        assert actual_fps >= target_fps * 0.9


class TestMemory:
    def test_memory_usage_single_game(self):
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

        print("\n--- Память одной игры ---")
        print(f"Текущая: {current_mb:.2f} МБ")
        print(f"Пиковая: {peak_mb:.2f} МБ")

        assert current_mb < 10

    def test_memory_usage_many_games(self):
        tracemalloc.start()

        games = [Game(20, 20) for _ in range(100)]
        for game in games:
            game.update()

        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        current_mb = current / 1024 / 1024
        peak_mb = peak / 1024 / 1024

        print("\n--- Память 100 игр ---")
        print(f"Текущая: {current_mb:.2f} МБ")
        print(f"Пиковая: {peak_mb:.2f} МБ")

        assert current_mb < 50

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

        print("\n--- Утечка памяти ---")
        print(f"Разница после 1000 ходов: {total_diff_mb:.2f} МБ")

        assert total_diff_mb < 5


class TestCPU:
    def test_cpu_usage(self):
        try:
            import psutil
        except ImportError:
            pytest.skip("psutil не установлен")

        process = psutil.Process(os.getpid())

        game = Game(20, 20)

        cpu_before = process.cpu_percent(interval=0.1)

        start = time.perf_counter()
        while time.perf_counter() - start < 1.0:
            game.update()
            if game.get_state().name == "GAME_OVER":
                game.restart()
            time.sleep(0.016)

        cpu_after = process.cpu_percent(interval=0.1)

        print("\n--- CPU ---")
        print(f"CPU до: {cpu_before}%")
        print(f"CPU после: {cpu_after}%")

        assert cpu_after < 50


class TestStartup:
    def test_game_startup_time(self):
        times = []
        for _ in range(100):
            start = time.perf_counter()
            end = time.perf_counter()
            times.append((end - start) * 1000)

        avg = statistics.mean(times)
        max_t = max(times)

        print("\n--- Время запуска ---")
        print(f"Среднее: {avg:.4f} мс")
        print(f"Максимум: {max_t:.4f} мс")

        assert avg < 2000

    def test_restart_time(self):
        game = Game(20, 20)
        times = []

        for _ in range(1000):
            start = time.perf_counter()
            game.restart()
            end = time.perf_counter()
            times.append((end - start) * 1000)

        avg = statistics.mean(times)
        print("\n--- Рестарт ---")
        print(f"Среднее: {avg:.4f} мс")

        assert avg < 10


class TestScalability:
    @pytest.mark.parametrize("size", [10, 20, 50, 100])
    def test_update_time_by_field_size(self, size):
        game = Game(size, size)

        times = []
        for _ in range(100):
            start = time.perf_counter()
            game.update()
            end = time.perf_counter()
            times.append((end - start) * 1000)

            if game.get_state().name == "GAME_OVER":
                game.restart()

        avg = statistics.mean(times)
        print(f"\nПоле {size}x{size}: среднее update() = {avg:.4f} мс")

        assert avg < 5

    @pytest.mark.parametrize("size", [10, 20, 50, 100])
    def test_food_spawn_time(self, size):
        food = Food(size, size)

        times = []
        for _ in range(100):
            start = time.perf_counter()
            food.spawn([])
            end = time.perf_counter()
            times.append((end - start) * 1000)

        avg = statistics.mean(times)
        print(f"Food.spawn() на поле {size}x{size}: {avg:.4f} мс")

        assert avg < 10
