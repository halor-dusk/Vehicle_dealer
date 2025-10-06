class Vehicle:
    def __init__(self, name: str, price: float, mileage: int = 0, rating: float = 0, state: bool = False):
        # Error handling
        if not name:
            raise ValueError("vehicle name should at least have one character")

        if price < 0:
            raise ValueError(f"vehicle price should be a positive number ('{price}' got)")

        if mileage < 0:
            raise ValueError(f"vehicle mileage should be a positive number ('{mileage}' got)")

        if not (0 <= rating <= 10):
            raise ValueError(f"vehicle rating should be a number between 0 and 10 ('{rating}' got)")

        # Public
        self.name = name
        self.price = price

        # Private
        self.mileage = mileage
        self.rating = rating
        self.sold = state

    def pack(self) -> tuple:
        return (
            self.name,
            f"{self.price:.2f} €",
            f"{self.mileage} km",
            f"{self.rating}/10",
            f"{'Sold' if self.sold else 'Avaliable'}"
        )

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError(f"vehicle price should be a positive number ('{value}' got)")

        self._price = value

    @property
    def mileage(self) -> int:
        return self._mileage

    @mileage.setter
    def mileage(self, value: int) -> None:
        if value < 0:
            raise ValueError(f"vehicle mileage should be a positive number ('{value}' got)")

        self._mileage = value

    @property
    def rating(self) -> float:
        return self._rating

    @rating.setter
    def rating(self, value: float) -> None:
        if not (0 <= value <= 10):
            raise ValueError(f"vehicle rating should be a number between 0 and 10 ('{value}' got)")

        self._rating = value

    @property
    def state(self) -> bool:
        return self.sold

    def sell(self) -> None:
        if self.state:
            raise RuntimeError("Vehicle already was sold")

        self.sold = True
