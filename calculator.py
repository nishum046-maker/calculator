A=int(input('Entre First number:'))
B=int(input('Entre second number:'))
C=input('Entre your operation:')
if C=='+':
    print(A+B)
elif C=='-':
    print(A-B)
elif C=='*': # *means multiply in python
    print(A*B)
elif C=='/': # *means divide in python
    print(A/B)
elif C=='//': # *means floor divide in python
    print(A//B)   
elif C=='^': # * means binary bits in python
    print(A^B)
elif C=='**': # *means power in python
     print(A**B)
elif C=='%': # *means remainder in python
    print(A%B)
elif C=='<': #* means greater and smaller in python
    print(A<B)
elif C=='>=': # *means greater equal in python
    print(A>=B)
elif C=='<=': # *means less than equal in python
    print(A>=B)
elif C=='&' : # *means AND operation in python
     print(A&B)
elif C=='|': # *means OR operation in python
     print(A|B)
elif C=='!=': # *means NOT Equal operation in python
     print(A!=B) 

else:
    print('Something went wrong.....')
    
    