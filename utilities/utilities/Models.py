import numpy as np
from dataclasses import dataclass

class Model():
    def __init__(self,name,initial_state):
        self.name=name
        self.state=initial_state

    def propogate(self,dt):
        raise NotImplementedError

@dataclass
class ModelOutput:
    state:list
        
class ThermalModel(Model):
    def __init__(self,
                 name,
                 initial_temps
                 ):
        super().__init__(name=name,
                         initial_state=ModelOutput(initial_temps))
        

    def propogate(self,dt):
        pass

tmod=ThermalModel('name',[4,6])
print(tmod.state)

    