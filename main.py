# from src.modules.person import Person

# per = Person('Andres', 25, '3191')
# per2 = Person('Nicolas', 19, 'carro')
# print(per.name)
# print(per.age)

# per.name = 'David'
# print(per.name)

# per.greet()

# value = per.add(1, 2)
# value2 = Person.add(2, 3)
# print(value)
# print(value2)

# per.species = 'Alien'
# Person.species = 'Car'
# print(per.species)

""" from src.modules.animal.dog import Dog

doberman = Dog('Pedro', 'Doberman', 2, 'Canino', 1.5)
doberman.breathe() """

from src.modules.first_task.electric import Electric

pikachu = Electric('Pikachu', 'Electric', 55, 40, 90, 50, 50)

pikachu.done()

print(f'Name: {pikachu.name}')
print(f'Special Attack: {pikachu.get_special_attack()}')
print(f'Special Defense: {pikachu.get_special_defense()}')

pikachu.set_special_attack(60)
pikachu.set_special_defense(55)

print(f'Special Attack: {pikachu.get_special_attack()}')
print(f'Special Defense: {pikachu.get_special_defense()}')

pikachu.attack()
pikachu.defense()
pikachu.do_special_attack()
pikachu.do_special_defense()
pikachu.move_front()
pikachu.move_back()
pikachu.move_left()
pikachu.move_right()
