import numpy as np


gravityA = np.array([0, -10.])
class PhysicsObject:
    def __init__(self, radius, mass, pos, velocity):
        self.radius = radius
        self.mass = mass
        self.pos = pos
        self.velocity = velocity
        self.acceleration = np.array([0.,0.])
        self.force = np.array([0.,0.])
    def applyForce(self, force):
        self.force += force
        
    def update(self, dt):
        self.applyForce(gravityA*self.mass)
        self.acceleration = self.force / self.mass
        self.velocity += self.acceleration * dt
        self.pos += self.velocity * dt
        self.force = np.array([0.,0.])
        if self.pos[1] < self.radius:
            self.pos[1] = self.radius
            self.velocity[1] = 0.
        


ob = PhysicsObject(5., 2., np.array([0., 100.]),  np.array([0., 0.]) )
for i in range(1000):
    ob.update(0.1)
    if ob.radius == ob.pos[1]:
        print(i * 0.1)