year=2026

'''if(year%400==0):
    print(year,"year is leap year")
else:
    if(year%4==0):
        if(year%100!=0):
            print(year,"year is leap year")
        else:
            print(year,"year is not year")
    else:
        print(year,"year is not leap year")
print("="*40)


if(year%400==0):
    print(year,"year is leap year")
elif(year%4==0 and year%100!=0):
    print(year,"year is leap year")
else:
    print(year,"year is not a leap year")

print("="*40)

if(year%400==0 or (year%4==0 and year%100!=0)):
    print(year,"year is leap year")
else:
    print(year,"year is not leap year")

print("="*40)
'''
"""for year in range(2000,2050):
    if(year%400==0 or (year%4==0 and year%100!=0)):
        print(year,"year is leap year")
    else:
        print(year,"year is not leap year")
"""
        
print("="*40)

start_y=int(input("enter start year:"))
end_y=int(input("enter end year:"))
for year in range(start_y,end_y):
    if(year%400==0 or (year%4==0 and year%100!=0)):
        print(year)
