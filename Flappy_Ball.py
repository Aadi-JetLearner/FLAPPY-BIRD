import pgzrun 
import os
os.environ["SDL_VIDEO_CENTERED"] = "1"
WIDTH = 700
HEIGHT  = 750
TITLE = "BOUNCY BALL"
GRAVITY = 2000.0

class Ball():
    def __init__(self,cx,cy,radius,color):
        self.radius = radius
        self.color = color
        self.cx = cx
        self.cy = cy
        self.vy = 0
        self.vx = 200
        

    def draw_circle(self):
        screen.draw.filled_circle((self.cx,self.cy),self.radius,self.color)
        screen.draw.filled_circle((230,120),self.radius,"green")
        screen.draw.filled_circle((550,120),self.radius,"blue")
        

Ball1 = Ball(50,100,40,"red")
def draw():
    screen.clear()
    Ball1.draw_circle()
    

def update(dt):
     uy = Ball1.vy
     Ball1.vy = Ball1.vy + GRAVITY*dt
     Ball1.cy= Ball1.cy + (uy + Ball1.vy) * 0.5 * dt
     if Ball1.cy > 750:
         Ball1.vy = -Ball1.vy * 0.82
         Ball1.cy = HEIGHT - Ball1.radius
     Ball1.cx = Ball1.cx + Ball1.vx * dt
     if Ball1.cx > 700 or Ball1.cx < 0:
         Ball1.vx = -Ball1.vx 
def on_key_down(key):
    if key == keys.SPACE:
         Ball1.cy = Ball1.cy - 56






     



pgzrun.go()




        


