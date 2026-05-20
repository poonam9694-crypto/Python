class Car:
    def __init__(self,brand,speed):
        self.__brand=brand
        self.__speed=speed

class B(Car):
    def m1(self):
         print("brand name is :", self.__brand)
obj=B("bmw",300)
obj.m1()