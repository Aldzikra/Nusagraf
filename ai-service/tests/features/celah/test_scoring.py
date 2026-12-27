from ai_service.features.celah.scoring import gap_score

MAX_ALONE = 20507
MAX_BOTH = 1699


def test_busy_but_rarely_combined_topic_scores_high():
    assert gap_score(4209, 39, MAX_ALONE, MAX_BOTH) == 42


def test_saturated_topic_scores_zero():
    # sanitasi: 10006 paper sendiri, 1699 bersama stunting
    assert gap_score(10006, 1699, MAX_ALONE, MAX_BOTH) == 0


def test_no_data_scores_zero():
    # belum ada paper sama sekali
    assert gap_score(0, 0, 0, 0) == 0


def test_no_combined_papers_does_not_crash():
    assert gap_score(4209, 0, MAX_ALONE, 0) == 84