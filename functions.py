def functions0(n):
    i=s=1 
    while s < n:
        i=i+1 
        s=s+i 
        print('*')
functions0(4)
'''
time complexity is O(1) note
that while the recurrence relation
looks exponential the solution to 
the recurrence relation here gives
a different result
'''
def functions1(n):
    i=s=1 
    while s < n:
        i=i+1 
        s=s+i 
        print('*')
functions1(10)

def functions2(n):
    i=1 
    count=0 
    while i*i<n:
        count=count +1 
    print(count)
functions2(10)

#what is the complexity of the preogrem givenbelw:
def functions3(n):
    count=0 
    for i in range(n/2,n):
        j=1 
        while j +n/2<=n:
            k=1 
            while k <=n:
                count=count+1 
                k=k*2 
            j=j+1 
    print(count)
functions3(10)

def functions4(n):
    count=0 
    for i in range(n/2,n):
        j=1 
        while j +n/2 <=n:
            k=1 
            while k <=n:
                count=count+1 
            j=j+1
    print(count)
functions4(10)