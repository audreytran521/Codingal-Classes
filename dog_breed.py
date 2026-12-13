class Dog:
    species = "Canine"

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display_info(self):
        print("Name:", self.name)
        print("Breed:", self.breed)
        print("Species:", self.species)
        print()


dog1 = Dog("buddy", "Golden Retriever")
dog2 = Dog("max", "German Shepherd")

dog1.display_info()
dog2.display_info()