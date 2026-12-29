import pytest
from expenses import to_cents, category, summary

@pytest.mark.parametrize("text, expected", [
    ("-54,30", -5430),
    ("1.850,00", 185000),
    ("-1.012,40", -101240),
    ("-54", -5400),
    ("-54,3", -5430),
    ("-0,50", -50),
])
def test_to_cents(text, expected):
    assert to_cents(text) == expected

def test_category_ignores_case():
    assert category("SUPERMARKET THE SQUARE") == category("Supermarket The Square") == "Food"

def test_income_does_not_count():
    assert summary([{"description": "SALARY", "amount": "1.850,00"}]) == {}

def test_expense_summary():
    rows = [
        {"description": "SALARY", "amount": "1.850,00"},
        {"description": "SUPERMARKET", "amount": "-54,30"},
        {"description": "Supermarket", "amount": "-1.012,40"},
        {"description": "CENTRAL CINEMA", "amount": "-17,80"},
    ]
    assert summary(rows) == {"Food": 106670, "Unclassified": 1780}
