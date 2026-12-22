#Mehrwan Group 
# Members: Hasnain Altaf, Inam Noor, Shahzad Parvaiz, Sahti Sayad, Zarnaz Qamber 
class basket:
    def __init__(self,location):
        self.location=location
        self.oranges=[]
    def add_orange(self,item):
        self.oranges.append(item)
    def sell_customer(self,c_name):
        print(f'{self.location} is sold to {c_name}')
    def discard(self):
        self.oranges.clear()
        print( 'spoiled oranges were discarded. ')
class barrel:
    def __init__(self,size):
        self.size = size
        self.apple= []
    def add_apple(self,item):
        self.apple.append(item)
class orange:
    def __init__(self,weight,orchard,date_picked):
        self.weight=weight
        self.orchard= orchard
        self.date_picked= date_picked
        self.basket= None
    def pick(self,basket):
        self.basket= basket
        basket.add_orange(self)
    def squeeze(self):
        juice_squeezed= self.weight * 0.5
        print(f"Juice squeezed from {self.weight}kg oranges is {juice_squeezed}ml.")
        return juice_squeezed

class apple:
    def __init__(self,color,weight):
        self.color=color
        self.weight=weight
        self.barrel= None
    def pick(self,barrel):
        self.barrel=barrel
        barrel.add_apple(self)


basket= basket("Section A")
barrel= barrel(50)

orange1= orange(1.5,"Quetta","2 september 2026",)
orange2= orange(3.4,"Naal","5 september 2026",)

apple1=apple("Red",4)
apple2=apple("Green",4)
orange1.pick(basket)
orange2.pick(basket)
apple1.pick(barrel)
apple2.pick(barrel)
orange1.squeeze()
basket.sell_customer("Local Market")
print("Number of oranges in basket:", len(basket.oranges))
print("Number of apples in barrel:", len(barrel.apple))

        
    

    

        