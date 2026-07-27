class ResturantTable:
    menus={
        'pizza':500,
        'cola':600,
        'apple juice':2000,
        'humburger':1000,
        'fried potato':1500
    }
    def __init__(self):
        self.total=0
        self.orders=[]
    def addOrder(self,order):
        self.orders.append(order)
        self.total+=self.menus[order]
    def printBill(self):
        for order in self.orders:
            print(f'{order} : {self.menus[order]}')
        print(f'Total price is {self.total}')
def startProgram():
    table=ResturantTable()
    while True:
        order=input('order : ')
        table.addOrder(order)
        another=input('order again ? y/n : ')
        if another == 'y':
            continue
        if another == 'n':
            table.printBill()
            break
startProgram()