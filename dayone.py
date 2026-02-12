class Goa:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def built(self):
        print("Goa plan is built")

    def plan(self):
        print("Plan is built by", self.name)

    def cancel(self):
        print("Goa Plan is cancelled")

g = Goa("Harini", 20)
g.built()
g.plan()
g.cancel()
