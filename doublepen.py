from vpython import *
import math
import time
import numpy as np
#---------------------------------------------------------------------------------------------------- Top Pendulum
penlen1 = float(input("Top Pendulum Length (metres) >>"))
theta1 = math.radians(float(input("Initial angle of displacement of top pendulum from vertical (degrees) >>> ")))
m1 =float(input("Top Mass (kg) >>> "))


#---------------------------------------------------------------------------------------------------- Bottom Pendulum

penlen2 = float(input("Bottom Pendulum Length (metres) >>> "))
theta2 = math.radians(float(input("Initial angle of displacement of bottom pendulum from vertical (degrees) >>> ")))
m2 = float(input("Bottom Mass (kg) >>> "))

dt = float(input("Timestep (seconds) >>> "))

t = 0

dtheta1 = 0
dtheta2 = 0

x1 = penlen1*math.sin(theta1)
y1 = penlen1*math.cos(theta1)

x2 = x1 + penlen2*math.sin(theta2)
y2 = y1 + penlen2*math.cos(theta2)

mass1 = sphere(pos = vector(x1,-y1,0),color = color.blue , radius = penlen1*0.08)
rod1 = cylinder(pos = vector(0,0,0),axis=vector(x1,-y1,0),color=color.blue,radius=penlen1*0.05)

mass2 = sphere(pos = vector(x2,-y2,0),color = color.red,radius = penlen2*0.08,make_trail = True)
rod2 = cylinder(pos = vector(x1,-y1,0),axis = vector(x2-x1,y1-y2,0),color = color.red,radius = penlen2*0.05)

ddmat = np.array([0,0])

while t < 1000:

    Cmat = np.array([[penlen2*m2*math.cos(theta2-theta1),-penlen2],[-penlen1*(m1+m2),penlen1*math.cos(theta2-theta1)]])
    Invmat = (1/(penlen1*penlen2*m2*(math.cos(theta2-theta1))**2-penlen1*penlen2*(m1+m2)))*Cmat
    eqnmat = np.array([[-1*dtheta1**2*penlen1*math.sin(theta2-theta1)-9.81*math.sin(theta2)],[penlen2*m2*dtheta2**2*math.sin(theta2-theta1)-(m1+m2)*9.81*math.sin(theta1)]])

    ddmat = np.dot(Invmat,eqnmat)

    ddtheta1 = ddmat[0,0]
    ddtheta2 = ddmat[1,0]
          
    dtheta1 += ddtheta1*dt
    dtheta2 += ddtheta2*dt

    theta1 += dtheta1*dt
    theta2 += dtheta2*dt

    x1 = penlen1*math.sin(theta1)
    y1 = penlen1*math.cos(theta1)

    x2 = x1 + penlen2*math.sin(theta2)
    y2 = y1 + penlen2*math.cos(theta2)

    mass1.pos = vector(x1,-y1,0)
    rod1.axis = vector(x1,-y1,0)

    mass2.pos = vector(x2,-y2,0)
    rod2.pos = vector(x1,-y1,0)
    rod2.axis = vector(x2-x1,y1-y2,0)

    time.sleep(dt)
    t += dt
    

    
