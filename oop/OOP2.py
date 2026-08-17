class car:
    def __init__(self,name,brand):
        self.name=name
        self.brand=brand
    def drive(self):
        print(f"driving the car {self.name}")
    def show_info(self):
        print(f"the car name is : {self.name} and the car`s brand is {self.brand}")
class battery:
    def charge(self):
        print("battery is charging")
    def check_range(self, current_charge):
        estimated_range = current_charge * 5
        print(f"estimated remaining range: {estimated_range} km")
class ele_car(car,battery):
    def __init__(self, name, brand):
        car.__init__(self,name,brand)
        battery.__init__(self)







my_car=ele_car(4210,"audi")
my_car.show_info()
my_car.drive()
my_car.charge()
my_car.check_range(15)