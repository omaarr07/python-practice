class Prey:
    def flee(self):
        print("The Animal Is Fleeing")
class Predator:
    def hunt(self):
        print("The Animal Is Hunting")

class Rabbit(Prey):
    pass
class Hawk(Predator):
    pass
class Fish(Prey,Predator):#multiple inheritance
    pass

rabbit=Rabbit()
hawk=Hawk()
fish=Fish()


rabbit.flee()