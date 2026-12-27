from ai_service.shared.openalex.query import any_of, both_of


def test_any_of_joins_terms_with_or():
    assert any_of(["pestisida", "pesticide"]) == '("pestisida" OR "pesticide")'


def test_both_of_combines_two_groups():
    assert both_of(["pestisida"], ["stunting"]) == '("pestisida") AND ("stunting")'