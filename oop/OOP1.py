class garage:
    def __init__(self,total_capacity):
        self.__avalible_slots=total_capacity
        self.__total_capacity=total_capacity
        self.__parked_cars = [] 
        self.__added_cars=[]
    def park_car(self,number_of_the_car_licence):
        if number_of_the_car_licence in self.__parked_cars:
            print("this car is already parked")
            return 0
        if self.__avalible_slots<=0:
            print("no avalible slots in this garage")
            return 0
        self.__parked_cars.append(number_of_the_car_licence)
        self.__avalible_slots-=1
        print("the car has been parked")

        
    def remove_car(self,number_of_the_removed_car):
        if number_of_the_removed_car not in self.__parked_cars:
            print("this car is not in this garage")
            return 0
        
        self.__avalible_slots+=1
        self.__parked_cars.remove(number_of_the_removed_car)
        print("the car has been removed")
        
    def add_car(self,number_of_the_car_licence):
        if number_of_the_car_licence in self.__added_cars:
            print("this car is already added")
            return 0
        print(f"the car {number_of_the_car_licence} has been added you should now park it")
        self.__added_cars.append(number_of_the_car_licence)
        
        
    def display_available_spots(self):
        print(self.__avalible_slots)






central_garage=garage(4)
central_garage.add_car(1590)
central_garage.add_car(1590)
central_garage.park_car(1590)
central_garage.display_available_spots()
central_garage.remove_car(1590)
central_garage.display_available_spots()