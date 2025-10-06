import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import csv
import re

from src.vehicles import Vehicle
from src.placeholderentry import PHEntry

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        # ***Program fonts***
        self.jetbrains_mono_big: tuple[str, int] = ("JetBrainsMono Nerd Font Mono", 64)
        self.jetbrains_mono_mid: tuple[str, int] = ("JetBrainsMono Nerd Font Mono", 20)

        # ***Vehicles in stock***
        # Process vehicles csv data to the right data type
        self.vehicles: list[Vehicle] = list()
        with open("vehicles.csv", "r") as vehicles_file:
            vehicles_data = csv.DictReader(vehicles_file)

            for row in vehicles_data:
                self.vehicles.append(Vehicle(
                    row['name'],
                    float(row['price']),
                    int(row['mileage']),
                    float(row['rating']),
                    bool(int(row['state']))
                ))

        # for vehicle in self.vehicles:
        #     print(vehicle.pack())

        self.init_header()
        self.init_manager()
        self.init_new_car()

        self.header.pack(side="top", padx=60)
        self.manager.pack(padx=60)
        self.new_car.pack(fill="x", padx=60)

    def init_header(self) -> None:
        """
        Initialize all the header variables and render in the screen,
        rendering a:
            - Logo image
            - Title
        """
        self.header = tk.Frame(self)
        self.header.configure(
            pady=5
        )

        self.logo = Image.open("assets/images/logo.png")
        self.logo = self.logo.resize((256, 256))
        self.logo = self.logo.crop((0, 64, 256, 256))
        self.logo = ImageTk.PhotoImage(self.logo)

        self.logo_widget = tk.Label(self.header, image=self.logo, height=128)
        self.header_title = tk.Label(self.header, text="Vehicle dealer", font=self.jetbrains_mono_big)
        self.header_title.configure(
            padx=10
        )

        self.logo_widget.grid(column=0, row=0)
        self.header_title.grid(column=1, row=0)

    def init_manager(self) -> None:
        """
        Initialize all the manager variable and also renders:
            - Vehicles table with columns
            - Right side buttons
            - Input fields
        """
        self.manager = tk.Frame(self)
        self.manager.configure(
            pady=5
        )

        # ***Start table and set columns***
        self.vehicles_table = ttk.Treeview(self.manager, columns=("name", "price", "mileage", "rating", "state"), show="headings")

        self.vehicles_table.heading("name", text="Name")
        self.vehicles_table.column("name", anchor="w")

        self.vehicles_table.heading("price", text="Price")
        self.vehicles_table.column("price", anchor="e")

        self.vehicles_table.heading("mileage", text="Mileage")
        self.vehicles_table.column("mileage", anchor="e")

        self.vehicles_table.heading("rating", text="Rating")
        self.vehicles_table.column("rating", anchor="center")

        self.vehicles_table.heading("state", text="State")
        self.vehicles_table.column("state", anchor="center")

        # ***Pack all vehicles***
        for vehicle in self.vehicles:
            self.vehicles_table.insert(parent="", index="end", values=vehicle.pack())

        # ***Right side buttons***
        self.sell_button = tk.Button(self.manager, text="Sell", command=self.sell_vehicle)
        self.sell_button.configure(
            bg="darkgreen",
            fg="grey",
            activebackground="green",
            activeforeground="white",
            width=16,
            height=4
        )

        self.buy_button = tk.Button(self.manager, text="Buy", command=self.buy_vehicle)
        self.buy_button.configure(
            width=16,
            height=4
        )

        self.delete_button = tk.Button(self.manager, text="Delete", command=self.delete_vehicle)
        self.delete_button.configure(
            bg="darkred",
            fg="grey",
            activebackground="red",
            activeforeground="white",
            width=16,
            height=4
        )

        self.vehicles_table.grid(column=0, row=0, columnspan=2, rowspan=4, sticky="ns")

        self.sell_button.grid(column=2, row=0, padx=10, pady=5)
        self.buy_button.grid(column=2, row=1, padx=10, pady=5)
        self.delete_button.grid(column=2, row=2, padx=10, pady=5)

    def init_new_car(self) -> None:
        """
        Initialize all the inputs fields variable adn renders:
            - Bottom title
            - Input fields and their labels
        """
        vprice = (self.register(self.only_numbers));
        vmile = (self.register(self.only_int));
        # ***Header***
        self.new_car = tk.Frame(self, bd=2, relief="sunken")
        self.new_car_title = tk.Label(self.new_car, text="New vehicle", font=self.jetbrains_mono_mid, anchor="center")

        # ***Input fields***
        self.name_label = tk.Label(self.new_car, text="Name:", font=self.jetbrains_mono_mid)
        self.name_field = PHEntry(self.new_car, placeholder="Car name", font=self.jetbrains_mono_mid)

        self.price_label = tk.Label(self.new_car, text="Price:", font=self.jetbrains_mono_mid)
        self.price_field = PHEntry(self.new_car, placeholder="9999.99", font=self.jetbrains_mono_mid, validate="key", validatecommand=(vprice, '%P'));

        self.mileage_label = tk.Label(self.new_car, text="Mileage:", font=self.jetbrains_mono_mid)
        self.mileage_field = PHEntry(self.new_car, placeholder="0", font=self.jetbrains_mono_mid, validate="key", validatecommand=(vmile, '%P'))

        self.new_car.grid_columnconfigure(0, weight=0)
        self.new_car.grid_columnconfigure(1, weight=1)
        self.new_car_title.grid(column=0, row=0, columnspan=2)

        # ***Pack all***
        self.name_label.grid(column=0, row=1, sticky="w", pady=10)
        self.name_field.grid(column=1, row=1, stick="we", pady=10, padx=10)

        self.price_label.grid(column=0, row=2, sticky="w", pady=10)
        self.price_field.grid(column=1, row=2, stick="we", pady=10, padx=10)

        self.mileage_label.grid(column=0, sticky="w", row=3, pady=10)
        self.mileage_field.grid(column=1, row=3, stick="we", pady=10, padx=10)

    def sell_vehicle(self) -> None:
        """
        Sell the focused vehicle in the table from stock
        if focused
        """
        item = self.vehicles_table.focus()
        if item:
            item_index = self.vehicles_table.index(item)
            self.vehicles_table.set(item, "state", "Vendido")
            self.vehicles[item_index].sell()
            print(self.vehicles[item_index].state)
            self.update_data()

    def buy_vehicle(self) -> None:
        """
        Add a new vehicle to stock
        """
        # ***Get and verify data***
        name = self.name_field.get()
        # print("Vehicle name:", name)
        if not name:
            print("Vehicle does not have a name")
            return

        price = float(self.price_field.get())
        # print("Vehicle price:", price)
        if not price and price != 0.0:
            print("Vehicle does not have a price")
            return

        mileage = int(self.mileage_field.get() or 0)
        # print("Vehicle mileage:", mileage)
        if not mileage and mileage != 0:
            print("Vehicle does not have a mileage")
            return

        # print("Vehicle bought")
        # ***Reset fields***
        self.name_field.delete(0, "end")
        self.price_field.delete(0, "end")
        self.mileage_field.delete(0, "end")

        # ***Create vehicle object and insert in the lists***
        new_vehicle = Vehicle(name, price, mileage)
        self.vehicles.append(new_vehicle)
        self.vehicles_table.insert(parent="", index="end", values=new_vehicle.pack())
        self.update_data()

    def delete_vehicle(self) -> None:
        """
        Delete the focused vehicle from stock if focused
        """
        item = self.vehicles_table.focus()
        if item:
            item_index = self.vehicles_table.index(item)
            self.vehicles_table.delete(item)
            self.vehicles.pop(item_index)
            self.update_data()

    def update_data(self) -> None:
        with open("vehicles.csv", "w") as vehicles_csv:
            vehicles_writer = csv.DictWriter(vehicles_csv, fieldnames=("name", "price", "mileage", "rating", "state"))
            vehicles_writer.writeheader()

            for vehicle in self.vehicles:
                vehicles_writer.writerow({
                    'name': vehicle.name,
                    'price': vehicle.price,
                    'mileage': vehicle.mileage,
                    'rating': vehicle.rating,
                    'state': int(vehicle.state)
                })

    def only_numbers(self, s: str, decimals: int = 2) -> bool:
        """
        Gets a string or a character and verify if it's a number
        Arguments:
            :str: s - String to check
        Returns:
            :bool: NONAME - If is a number or not
        """
        return re.search(r"^\d*\.?\d{0," + str(decimals) + r"}$", s) != None

    def only_int(self, s: str) -> bool:
        """
        Gets a string or a character and verify if it's a integer
        Arguments:
            :str: s - String to check
        Returns:
            :bool: NONAME - If is a integer or not
        """
        return s.isdigit() or s == ""

def main() -> None:
    root = App()
    root.title("Vehicles dealer")
    # root.iconbitmap("icon.ico")

    root.configure(
        padx=10,
        pady=10
    )
    root.mainloop()

if __name__ == "__main__":
    main()
