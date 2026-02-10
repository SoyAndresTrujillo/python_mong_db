from src.modules.animal.animal import Animal

class Dog(Animal):
  def __init__(self, name, species, age, breed, velocity_reflex):
    super().__init__(name, species, age)
    self.breed = breed
    self.velocity_reflex = velocity_reflex

  # Abstract method
  def hunt(self):
    print(f'The dog {self.name} is hunting mouses')

  # Polymorphism
  def breathe(self):
    print('The dog is breathing')