number = int(input("Ведите  число  больше 99: "))

sot  = (number % 1000)//100
des = (number % 100)//10
edin =  number % 10
print( edin, des, sot)