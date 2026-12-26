class Restaurant():
    def __init__(self,restaurant_name,cuisine_type):
            self.restaurant_name = restaurant_name
            self.cuisine_type = cuisine_type
            self.flavors = 'vanilla'

    def describe_restaurant(self):
        print( f" Here is the restauran named {self.restaurant_name.title()}")
        print( f" The cuisine types available here is  {self.cuisine_type.title()}")

    def open_restaurant(self):
        print(f" The restuarant {self.restaurant_name.title()} is opened ")

    def available_flavors(self):
         print("follwoing flavor ice creams are available", self.flavors)
