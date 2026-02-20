'''cities=["chennai","mumbai","delhi","mumbai","pune","mumbai"]
print(cities)
city="pune"
cities.append(city)
print(cities)
city="Banglore"
cities.insert(1,city)
print(cities)
other_cities=["Goa","kochi","Trichy"]
cities.extend(other_cities)
print(cities)

print("*"*40)
for c in cities:
    print(c)
    
print("*"*40)

cities.sort()
print(cities)
for c in cities:
    print(c)

print(cities.count("mumbai"))

cities.pop()
print(cities)
cities.remove("mumbai")
print(cities)

print(cities.clear())
print(cities)
'''
'''
#------------------Tuple----------------
name=("nickson","girish","stephan","lalith","saran")
print(name)
print(name[2])
for n in name:
    print(n)
'''

'''
#------------------Dictionary----------------

profile={"name":"nickson","age":24,"gender":"male","company":"changepond"}
print(profile)
print("age of",profile["name"],"is",profile["age"])
print("*"*50)

for k in profile.keys():
    print(k)

for v in profile.values():
    print(v)

for (k,v) in profile.items():
    print(k,":",v)

profile["city"]="rameswaram"
print(profile)

print(profile.get("name"))

print(profile.pop("company"))
print(profile.clear())

'''

#------------------Set----------------

temp_mon={99.6,101.5,99.6,100,101,99.6,100}
temp_tue={99.6,101.5,98.6,100,100,99.5,100}

print(temp_mon.union(temp_tue))

print(temp_mon.intersection(temp_tue))

print(temp_mon-temp_tue)

print(temp_tue-temp_mon)

temp_mon.add(92)
print(temp_mon)







    
