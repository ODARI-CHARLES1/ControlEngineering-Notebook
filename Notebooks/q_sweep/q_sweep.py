import numpy as np 
import matplotlib.pyplot as plt 
from control import matlab as mt 

w=159
q=np.arange(0.1,10,1)

for i in range(len(q)):
    num=[w**2]
    den=[1,w/(q[i]),w**2]
    sys=mt.tf(num,den)
    sys_info=mt.stepinfo(sys)
    #print(sys_info['SettlingTime'])
    #step response 
    y,t=mt.step(sys)

    #plotting the value of right agaisnt the settling time against q
   # plt.plot(t,sys_info.SettlingTime)
   # plt.plot(t,y,label=f"q={q[i]}")
plt.legend()
plt.show() 

