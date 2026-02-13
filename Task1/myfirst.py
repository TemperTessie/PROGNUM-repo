#!/usr/bin/env python
# coding: utf-8

# In[ ]:


Answers for Week 1

* Name: Thieme Dijksterhuis
* Username: tjdijksterhuis
* Student s-number: s6369561
* Group (AS1, etc.): AS2


# In[6]:


x=22/7


# $$y=\frac{sin(x)}{x}$$

# In[1]:


pi = 22/7


# ![angry%20smiley%20face.png](attachment:angry%20smiley%20face.png)

# In[2]:


x1 = 10
x2 = 22/7
print(x1, end=" ")
print(x2, end=" ")


# In[12]:


# Question 1.3
# six factorial, calculated as x

x=6
x*=5
x*=4
x*=3
x*=2

print("6! =", x)


# In[14]:


#Question 1.4

#known values
h=6.626068e34
c=299792458
f=2.42*(10**28)
labda=1/f

#formula energy of a single photon
E=((h*c)/labda)

print("E is", E)


# In[15]:


import keyword
print(*keyword.kwlist[:10], sep=", ")   # Slice a sequence of words
print(*keyword.kwlist[10:20], sep=", ")
print(*keyword.kwlist[20:30], sep=", ")
print(*keyword.kwlist[30:], sep=", ")


# In[27]:


#Question 1.5 (quiz)

#Import gravity
from scipy.constants import G

#known values
m1 = 7.342e22
m2 = 5.9722e24
r  = 385000.6

#Use the given formula for gravitational pull
F=((G*m1*m2)/r**2)

print("F =", F)


# In[ ]:




