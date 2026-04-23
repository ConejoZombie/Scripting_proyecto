##Chebyshev Filter Design 
# analog and digital

#import the dependency 
import  numpy as np
import matplotlib.pyplot as plt
import scipy as sp

#noise signal 
A = 1 #Amplitud
f = 100 #frequency
fs = 20*f #sampling frequency
samples = 500 
t = np.arange(samples)/fs

sig = A*np.sin(2*np.pi*f*t)

sig_with_noise = sig+np.random.normal(0, 0.5, np.size(sig)) #adding noise to a signal using the size of the original signal and configurate the distribution of the noise 

plt.figure(figsize=(12,4))
plt.plot(t, sig)
plt.plot(t, sig_with_noise)

#cheby type I

N = 3 # 2+2+2+1 order of the filter
ripple = 5 # amplitude fluctiation o attenuation
fc = f

sos = sp.signal.cheby1(N, ripple, fc, 'low', fs=fs, analog= False, output='sos') #sos = second order section

filtered_signal = sp.signal.sosfilt(sos, sig_with_noise) #filter of the signal.

plt.figure(figsize=(12,4))
plt.plot(t, sig_with_noise) 
plt.plot(t, filtered_signal)