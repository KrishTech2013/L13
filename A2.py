NumberOfRows = int(input("Enter the number of rows for your Floyed's triangle: "))
n = 1
for i in range(NumberOfRows+1):
    for Triangle in range(i):
        print(n,end = " ")
        n+=1
    print()