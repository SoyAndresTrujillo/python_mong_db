from animal import Animal

class Cat(Animal):
  def __init__(self, name, species, age, breed, fight_skill):
    super().__init__(name, species, age)
    self.breed = breed
    self.fight_skill = fight_skill

  # Abstract method
  def purr(self):
    print(f'The cat {self.name} is purring')

  # Polymorphism
  def breathe(self):
    print('The cat is breathing while are sleeping')