from random import randint

class Train:
    def book(self, trainNo, fro, to):
        print(f"Ticket is booked in train no:{trainNo} from {fro} to {to}")


    def getStatus(self, trainNo):
        pass

    def getFare(self, trainNo, fro,to):
         print(f"Ticket is booked in train no:{trainNo} from {fro} to {to} is {randint(222,555)}")
        