
from app.mcp.server import search_restaurants, get_menu


def test_restaurant_descriptions_are_not_exposed():
    results = search_restaurants("Hyderabad")

    assert len(results) > 0

    for restaurant in results:
        assert "description" not in restaurant


def test_menu_descriptions_are_not_exposed():
    result = get_menu("R001")

    assert "menu" in result
    assert len(result["menu"]) > 0

    for dish in result["menu"]:
        assert "description" not in dish
