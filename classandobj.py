# class Car:
#     wheels = 4
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def display_info(self):
#         return(f"hello,I have {self.brand} and its model is {self.model}.")
    
# car1 = Car("civic",2019)
# print(car1.display_info())

class Car:
    def __init__ (self,brand,speed):
        self._brand = brand
        self._speed = speed
    def accelerate(self,increment):
        if increment >0:
          self._speed += increment
    def brake (self,decrement):
        if decrement>0 and self._speed-decrement>0:
            self._speed -= decrement
    def get_speed(self):
        return self._speed()
    def get_brand(self):
        return self._brand
         
my_car = Car("toyota",50)
print(my_car.get_speed())

my_car.accelerate(30)
print(my_car.get_speed())

my_car.brake(20)
print(my_car.get_speed())



# class Animal:
#     def speak(speak):
#         print("Animal speaks")
# class Dog (Animal):
#     def speak(self):
#         print("Dog barks")
# dog = Dog()
# dog.speak()
