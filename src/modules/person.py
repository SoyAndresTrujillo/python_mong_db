class Person:
    # Class attributes: we can share this attribute with all instances
    species = "Human"
    
    # Constructor
    # Instance attributes: we could use the vars into the context of the instance
    # __private: private attribute and allowed to use into the class
    def __init__(self, name, age, secret):
        self.name = name
        self.age = age
        self.__private = secret
    
    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old and my secret is {self.__private}")
    
    def get_private(self):
        return self.__private
    
    def set_private(self, new_secret):
        self.__private = new_secret

    # Static method: we could use without create an instance, just call the class
    # @staticmethod: decorator to define a static method
    # The static method doesn't have access to the instance but it can access to the class 
    @staticmethod
    def add(number_one, number_two):
        return number_one + number_two
      
# OOP
# Encapsulation: used to private and public attributes