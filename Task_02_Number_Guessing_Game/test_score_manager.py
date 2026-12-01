
import score_manager


def test_record_score(tmp_path, monkeypatch):
    monkeypatch.setattr(
        score_manager,
        "SCORE_FILE",
        tmp_path / "scores.json"
    )

    result = {
        "difficulty": "Easy",
        "score": 900,
        "attempts": 1,
        "won": True
    }

    record = score_manager.record_score("suba", result)

    assert record["player"] == "suba"
    assert record["score"] == 900
    assert record["won"] is True
    assert len(score_manager.load_scores()) == 1


def test_get_high_scores(tmp_path, monkeypatch):
    monkeypatch.setattr(
        score_manager,
        "SCORE_FILE",
        tmp_path / "scores.json"
    )

    scores = [
        {"player": "A", "score": 300},
        {"player": "B", "score": 900},
        {"player": "C", "score": 500}
    ]

    score_manager.save_scores(scores)

    high_scores = score_manager.get_high_scores()

    assert high_scores[0]["player"] == "B"
    assert high_scores[1]["player"] == "C"
    assert high_scores[2]["player"] == "A"


def test_get_player_statistics(tmp_path, monkeypatch):
    monkeypatch.setattr(
        score_manager,
        "SCORE_FILE",
        tmp_path / "scores.json"
    )

    scores = [
        {"player": "suba", "score": 900, "won": True},
        {"player": "suba", "score": 0, "won": False},
        {"player": "suba", "score": 700, "won": True},
        {"player": "other", "score": 500, "won": True}
    ]

    score_manager.save_scores(scores)

    stats = score_manager.get_player_statistics("suba")

    assert stats["total_games"] == 3
    assert stats["wins"] == 2
    assert stats["losses"] == 1
    assert stats["total_score"] == 1600
    assert stats["best_score"] == 900
    assert stats["win_percentage"] == 66.67


def test_player_statistics_case_insensitive(tmp_path, monkeypatch):
    monkeypatch.setattr(
        score_manager,
        "SCORE_FILE",
        tmp_path / "scores.json"
    )

    scores = [
        {"player": "suba", "score": 500, "won": True}
    ]

    score_manager.save_scores(scores)

    stats = score_manager.get_player_statistics("SUBA")

    assert stats["total_games"] == 1
    assert stats["wins"] == 1


def test_empty_player_statistics(tmp_path, monkeypatch):
    monkeypatch.setattr(
        score_manager,
        "SCORE_FILE",
        tmp_path / "scores.json"
    )

    stats = score_manager.get_player_statistics("unknown")

    assert stats["total_games"] == 0
    assert stats["wins"] == 0
    assert stats["losses"] == 0
    assert stats["win_percentage"] == 0
