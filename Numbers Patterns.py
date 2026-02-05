# 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
# 5 5 5 5 5 

rows=6
for i in range(1,rows):
    for j in range(1,i+1):
        print(i,end=' ')
    print()

# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 

rows=6
for i in range(1,rows):
    for j in range(1,i+1):
        print(j,end=' ')
    print()

# 1 1 1 1 1 1 1 
# 2 2 2 2 2 2 
# 3 3 3 3 3 
# 4 4 4 4 
# 5 5 5 
# 6 6 
# 7 

n=7
for i in range(n):
    for j in range(n-i):
        print(i+1,end=' ')     
    print()

# 9 9 9 9 9 9 9 9 9 
# 9 9 9 9 9 9 9 9 
# 9 9 9 9 9 9 9 
# 9 9 9 9 9 9 
# 9 9 9 9 9 
# 9 9 9 9 
# 9 9 9 
# 9 9 
# 9


number=9
for i in range(number):
    for j in range(number-i):
        print(number,end=' ')
    print()

# 0 1 2 3 4 5 
# 0 1 2 3 4 
# 0 1 2 3 
# 0 1 2 
# 0 1 

n=5
for i in range(n):
    for j in range(n+1-i):
        print(j,end=' ')
    print()

# 1
# 3 3
# 5 5 5
# 7 7 7 7
# 9 9 9 9 9
# 11 11 11 11 11 11
# 13 13 13 13 13 13 13
# 15 15 15 15 15 15 15 15
# 17 17 17 17 17 17 17 17 17

rows=9
for i in range(rows):
    for j in range(i+1):
        print(((i*2)+1),end=' ')
    print()

# 5 5 5 5 5
# 4 4 4 4
# 3 3 3
# 2 2
# 1

rows=5
for i in range(rows,0,-1):
    for j in range(i):
        print(i,end=' ')
    print()

# 1
# 2 1
# 3 2 1
# 4 3 2 1
# 5 4 3 2 1

number=6
for i in range(1,number):
    for j in range(i):
        print(i-j,end=' ')
    print()

# 5 4 3 2 1
# 4 3 2 1
# 3 2 1
# 2 1
# 1
     
rows=5
for i in range(rows,0,-1):
    for j in range(i):
        print(i-j,end=' ')
    print()

#           1
#         1 2
#       1 2 3
#     1 2 3 4
#   1 2 3 4 5

for i in range(1,6):
    num=1
    for j in range(6,0,-1):
        if j>i:
            print(' ',end=' ')          
        else:
            print(num,end=' ')
            num+=1
    print()

# 1 2 3 4 5 
# 2 2 3 4 5 
# 3 3 3 4 5 
# 4 4 4 4 5 
# 5 5 5 5 5

for i in range(1,6):
    for j in range(1,6):
        if j<=i:
            print(i,end=' ')
        else:
            print(j,end=' ')
    print()