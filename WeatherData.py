class WeatherRecord:
    def __init__(self, date, city, temperature):
        self.date = date
        self.city = city
        self.temperature = temperature

    def __str__(self):
        return self.date + " " + self.city + " " + str(self.temperature)


class WeatherDataStorage:
    def __init__(self, years, cities):
        self.years = years
        self.cities = cities
        self.data = [[None for j in range(len(cities))] for i in range(len(years))]

    def getIndex(self, year, city):
        r = self.years.index(year)
        c = self.cities.index(city)
        return r, c

    def insert(self, record):
        yr = int(record.date.split("-")[0])
        r, c = self.getIndex(yr, record.city)
        self.data[r][c] = record.temperature

    def delete(self, city, year):
        r, c = self.getIndex(year, city)
        self.data[r][c] = None

    def retrieve(self, city, year):
        r, c = self.getIndex(year, city)
        return self.data[r][c]

    def populateArray(self, records):
        for rec in records:
            self.insert(rec)

    def rowMajorAccess(self):
        for i in range(len(self.years)):
            for j in range(len(self.cities)):
                print(self.years[i], self.cities[j], ":", self.data[i][j])

    def columnMajorAccess(self):
        for j in range(len(self.cities)):
            for i in range(len(self.years)):
                print(self.years[i], self.cities[j], ":", self.data[i][j])

    def handleSparseData(self):
        sparse = {}
        for i in range(len(self.years)):
            for j in range(len(self.cities)):
                if self.data[i][j] != None:
                    sparse[(self.years[i], self.cities[j])] = self.data[i][j]
        return sparse

    def analyzeComplexity(self):
        print("Insert -> O(1)")
        print("Delete -> O(1)")
        print("Retrieve -> O(1)")
        print("Space -> O(rows*cols)")
        print("Sparse -> O(nz)")  # nz = non zero entries


def menu():
    years = [2023, 2024, 2025]
    cities = ["Gurgaon", "Ladakh", "Goa", "Chennai"]
    storage = WeatherDataStorage(years, cities)

    records = [
        WeatherRecord("2023-06-10", "Gurgaon", 40.5),
        WeatherRecord("2023-07-15", "Goa", 31.0),
        WeatherRecord("2024-05-12", "Ladakh", 18.3),
        WeatherRecord("2025-08-20", "Chennai", 35.7),
        WeatherRecord("2025-09-14", "Gurgaon", 38.5)
    ]
    storage.populateArray(records)

    while True:
        print("\n1.Insert\n2.Delete\n3.Retrieve\n4.RowMajor\n5.ColumnMajor\n6.Sparse\n7.Complexity\n8.Exit")
        ch = int(input("Enter choice: "))
        if ch == 1:
            d = input("Date (yyyy-mm-dd): ")
            c = input("City: ")
            t = float(input("Temperature: "))
            rec = WeatherRecord(d, c, t)
            storage.insert(rec)
        elif ch == 2:
            c = input("City: ")
            y = int(input("Year: "))
            storage.delete(c, y)
        elif ch == 3:
            c = input("City: ")
            y = int(input("Year: "))
            print("Value:", storage.retrieve(c, y))
        elif ch == 4:
            storage.rowMajorAccess()
        elif ch == 5:
            storage.columnMajorAccess()
        elif ch == 6:
            print(storage.handleSparseData())
        elif ch == 7:
            storage.analyzeComplexity()
        elif ch == 8:
            print("Exiting...")
            return
        else:
            print("Invalid choice")


menu()
