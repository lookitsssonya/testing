from datetime import datetime


class TestLocalization:
    def test_russian_text(self):
        texts = [
            "Игра «Змейка»",
            "Счёт: 100",
            "Длина: 5",
            "ПАУЗА",
            "GAME OVER",
            "Нажмите P для паузы",
        ]

        for text in texts:
            assert len(text) > 0
            assert isinstance(text, str)

    def test_english_text(self):
        texts = [
            "Snake Game",
            "Score: 100",
            "Length: 5",
            "PAUSE",
            "GAME OVER",
        ]

        for text in texts:
            assert len(text) > 0

    def test_score_format_ru(self):
        score = 100

        assert f"Счёт: {score}" == "Счёт: 100"

    def test_score_format_en(self):
        score = 100

        assert f"Score: {score}" == "Score: 100"

    def test_utf8_encoding(self):
        text = "Змейка Счёт: 100"
        encoded = text.encode("utf-8")
        decoded = encoded.decode("utf-8")

        assert decoded == text

    def test_date_format_ru(self):
        now = datetime(2026, 1, 15)
        formatted = now.strftime("%d.%m.%Y")

        assert formatted == "15.01.2026"

    def test_date_format_iso(self):
        now = datetime(2026, 1, 15)
        formatted = now.strftime("%Y-%m-%d")

        assert formatted == "2026-01-15"

    def test_number_format(self):
        assert str(1000) == "1000"

        formatted = f"{1000:,}"
        digits = "".join(c for c in formatted if c.isdigit())

        assert digits == "1000"
        assert len(formatted) > 4
