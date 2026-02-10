from abc import ABC, abstractmethod


class Animal(ABC):
  def __init__(self, name, species, age):
    self.age = age
    self.name = name
    self.species = species

  # Abstract: low level of details
  # This method must be implemented in the child class as required
  @abstractmethod
  def breathe(self):
    pass
