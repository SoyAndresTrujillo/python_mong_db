from src.modules.first_task.pokemon import Pokemon

class Electric(Pokemon):
  def __init__(self, name: str, type: str, attack_power: int, defense_power: int, velocity: int, special_attack: int, special_defense: int):
    super().__init__(name, type, attack_power, defense_power, velocity)
    self.__special_attack = special_attack
    self.__special_defense = special_defense

  def get_special_attack(self):
    return self.__special_attack

  def set_special_attack(self, value: int):
    self.__special_attack = value

  def get_special_defense(self):
    return self.__special_defense

  def set_special_defense(self, value: int):
    self.__special_defense = value

  def do_special_attack(self):
    print(f'{self.name} uses Thunderbolt with super powers!')
    
  def do_special_defense(self):
    print(f'{self.name} defends with Quick Attack with super powers!')

  def attack(self):
    print(f'{self.name} uses Thunderbolt!')
    
  def defense(self):
    print(f'{self.name} defends with Quick Attack!')
    
  def move_front(self):
    print(f'{self.name} moves forward!')
    
  def move_back(self):
    print(f'{self.name} moves backward!')
    
  def move_left(self):
    print(f'{self.name} moves left!')
    
  def move_right(self):
    print(f'{self.name} moves right!')
