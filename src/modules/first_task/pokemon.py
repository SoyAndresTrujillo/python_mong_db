from abc import ABC, abstractmethod

class Pokemon(ABC):
  hp = 100
  level = 1

  def __init__(self, name: str, type: str, attack_power: int, defense_power: int, velocity: int):
    self.name = name
    self.type = type
    self.attack_power = attack_power
    self.defense_power = defense_power
    self.__velocity = velocity

  def done(self):
    print (f'The pokemon {self.name} has been done')

  def get_velocity(self):
    return self.__velocity

  def set_velocity(self, value: int):
    self.__velocity = value
    
  # Abstract methods
  @abstractmethod
  def attack(self):
    pass
    
  @abstractmethod
  def defense(self):
    pass
    
  @abstractmethod
  def move_front(self):
    pass
    
  @abstractmethod
  def move_back(self):
    pass
    
  @abstractmethod
  def move_left(self):
    pass
    
  @abstractmethod
  def move_right(self):
    pass

