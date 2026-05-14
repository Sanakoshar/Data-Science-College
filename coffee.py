from abc import ABC, abstractmethod

# ABSTRACT CLASS
class Coffee(ABC):

    def __init__(self, name, recipe):
        self.name = name

        # ENCAPSULATION
        self.__recipe = recipe

    def get_recipe(self):
        return self.__recipe

    @abstractmethod
    def prepare(self):
        pass


# LATTE CLASS
class Latte(Coffee):

    def __init__(self):
        super().__init__(
            "Latte",
            ["Milk", "Espresso", "Foam"]
        )

    def prepare(self):
        print("\nPreparing Latte...\n")
        self.print_coffee()
        print("Recipe:", self.get_recipe())

    def print_coffee(self):

        print("   ###########")
        print("  #############")
        print(" ################")
        print(" ################")
        print(" ################")
        print(" ###############")
        print("  \\___________/")


# MOCHA CLASS
class Mocha(Coffee):

    def __init__(self):
        super().__init__(
            "Mocha",
            ["Chocolate", "Milk", "Espresso"]
        )

    def prepare(self):
        print("\nPreparing Mocha...\n")
        self.print_coffee()
        print("Recipe:", self.get_recipe())

    def print_coffee(self):

        print("   @@@@@@@@@@@")
        print("  @@@@@@@@@@@@@")
        print(" @@@@@@@@@@@@@@@")
        print(" @@@@@@@@@@@@@@@")
        print(" @@@@@@@@@@@@@@@")
        print("  @@@@@@@@@@@@@")
        print("   \\_________/")



# AMERICANO CLASS
class Americano(Coffee):

    def __init__(self):
        super().__init__(
            "Americano",
            ["Water", "Espresso"]
        )

    def prepare(self):
        print("\nPreparing Americano...\n")
        self.print_coffee()
        print("Recipe:", self.get_recipe())

    def print_coffee(self):

        print("   ***********")
        print("  *************")
        print(" ****************")
        print(" ****************")
        print(" ****************")
        print("  **************")
        print("   \\__________/")



# COFFEE MACHINE
print("====== COFFEE MACHINE ======")
print("1. Latte")
print("2. Mocha")
print("3. Americano")

choice = input("\nEnter your choice: ")

if choice == "1":
    coffee = Latte()

elif choice == "2":
    coffee = Mocha()

elif choice == "3":
    coffee = Americano()

else:
    print("Invalid Choice")
    exit()

coffee.prepare()