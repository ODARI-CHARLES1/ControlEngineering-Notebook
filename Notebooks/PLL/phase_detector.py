import numpy as np 
import matplotlib.pyplot as plt 
from control import matlab as mt 
import math 

#Parameters
phase=np.arange(0,190,10)
w=159*2*np.pi 
Q=1
f=1e3 
t=np.linspace(0,10e-3,1000)

#model of a lowpass filter 
num=[w**2]
den=[1,w/Q,w**2]
lpf=mt.tf(num,den)

v_out=[]
v_out_lpf=[]
#Finding the mean instead of using a lowpass filter 
for i in range(len(phase)):
    v=np.sin(2*np.pi*t)*np.cos(2*np.pi*t-math.radians(phase[i]))
    v_out.append(np.mean(v))

for i  in range(len(phase)):
    v=np.sin(2*np.pi*f*t)*np.cos(2*np.pi*f*t-math.radians(phase[i]))
    u=np.ones(len(t))*v
    y,t,x=mt.lsim(lpf,u,t)
    plt.plot(t,y,label=f"phase={phase[i]}")
plt.legend()
plt.show()

