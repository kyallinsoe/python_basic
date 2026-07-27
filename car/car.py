class Car :
    sterringWheels=1#class level attributes for same tasks
    def __init__(self,name,wheels):# object equal to class def name and wheels dynamically
        self.name=name#instance level attributes for different tasks
        self.wheels=wheels
    def drive(self):
        print(f'{self.name} is a luxury car in the world')
    @classmethod
    def common(cls):
        print(f'all car has only {cls.sterringWheels} sterring wheel')
toyota=Car("Toyota",4)
toyota.drive()
print(toyota.sterringWheels)
mercedes=Car("Mercedes",4)
mercedes.drive()
