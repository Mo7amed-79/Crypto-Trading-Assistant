from app.models.market import Price


def test_price_model():
    p = Price(symbol='bitcoin', price=42000.0)
    assert p.symbol == 'bitcoin'
    assert p.price == 42000.0
