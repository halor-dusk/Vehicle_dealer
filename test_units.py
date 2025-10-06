from src.vehicles import Vehicle
import pytest

def test_Vehicle() -> None:
    nissan = Vehicle("Nissan leaf", 25670, 0, 7.9, False)
    assert nissan.name == "Nissan leaf"
    assert nissan.price == 25670
    assert nissan.mileage == 0
    assert nissan.rating == 7.9
    assert nissan.sold == False

    nissan.sell()
    assert nissan.sold == True
    with pytest.raises(RuntimeError):
        nissan.sell()

    pegiot = Vehicle("Voyah courage", 0, 6000, 0.0, True)
    assert pegiot.name == "Voyah courage"
    assert pegiot.price == 0
    assert pegiot.mileage == 6000
    assert pegiot.rating == 0.0
    assert pegiot.sold == True

    assert pegiot.pack() == (
        pegiot.name,
        f"{pegiot.price:.2f} €",
        f"{pegiot.mileage} km",
        f"{pegiot.rating}/10",
        f"{'Sold' if pegiot.sold else 'Avaliable'}"
    )

def test_Vehicle_setters() -> None:
    corolla = Vehicle("Toyota Corolla", 20000, 3000, 9.0, False)

    with pytest.raises(ValueError):
        corolla.price = -1

    with pytest.raises(ValueError):
        corolla.mileage = -1

    with pytest.raises(ValueError):
        corolla.rating = -1

    with pytest.raises(ValueError):
        corolla.rating = 11

def test_invalid_Vehicle() -> None:
    with pytest.raises(ValueError):
        Vehicle("", 10000, 1000, 10, False)

    with pytest.raises(ValueError):
        Vehicle("Nissan leaf", -1, 1000, 10, False)

    with pytest.raises(ValueError):
        Vehicle("Nissan leaf", 10000, -90, 10, False)

    with pytest.raises(ValueError):
        Vehicle("Nissan leaf", 10000, 1000, 11, False)

    with pytest.raises(ValueError):
        Vehicle("Nissan leaf", 10000, 1000, -1, False)
