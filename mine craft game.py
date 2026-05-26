from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
app = Ursina()
class Game(Button):
    def __init__(self,position=(0,0,0)):
        super().__init__(
            parent= scene,
            position = position,
            model = 'cube',
            origin_y=.5,
            texture='white_cube',
            color = color.color(0,0,random.uniform(64,32.0)),
            highlight = color.red
            )
    def input(self,key):
        if self.hovered:
            if key == 'right mouse down':
                build = Game(position=self.position + mouse.normal)
            if key == 'left mouse down':
                destroy(self)
for z in range(8):
    for x in range(8):
        rako = Game(position=(x,0,z))
player = FirstPersonController()
app.run()
