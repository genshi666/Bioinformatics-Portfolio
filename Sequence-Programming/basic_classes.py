class Circle():
    def __init__(self, color, radius):
        self.color = color
        self.radius = float(radius)

    def diameter(self):
        return self.radius * 2

    def circumfrence(self):
        return self.radius * 2 * 3.14

    def isRed(self):
        return self.color == 'red'


class GraduateStudent():
    def __init__(self, first_name, last_name, year, major):
        self.first_name = first_name
        self.last_name = last_name
        self.year = int(year)
        self.major = major

    def year_matriculated(self):
        return 2020 - self.year


def main():
    c1 = Circle("red", 2)
    print("The dimeter of the circle is:", c1.diameter())
    print("The circumfrence of the circle is:", c1.circumfrence())
    print("Is the circle red?", c1.isRed())

    g1 = GraduateStudent("Alex", "Example", 2018, "cs")
    print("The year of the student matriculated is:", g1.year_matriculated())


if __name__ == '__main__':
    main()
