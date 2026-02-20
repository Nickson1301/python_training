#1st question
num1=2000
num2=3200
for num in range(num1,num2):
    if(num %7==0 and num%5!=0):
        print(num)


print("="*30)

#2nd question

num=int(input("enter the number :"))
fact=1
for i in range(fact,num+1):
    fact=fact*i
print(fact)



print("="*30)



#3
rev=0
num=int(input("enter number:"))
end=len(str(num))
for i in range(1,end+1):
    digit=num%10
    rev=rev*10+digit
    num=num//10
print(rev)


print("="*30)
                                

#4
words="This is a python programming language it is highlevel"
space=words.replace(" ","")
vowels=0
consonants=0
for ch in space.lower():
    if(ch=="a" or ch=="e" or ch=="o" or ch=="i" or ch=="u"):
        vowels=vowels+1
    else:
        consonants=consonants+1
print(vowels)
print(consonants)



print("="*30)



#5

letter="This is a python programming language it is highlevel"
words=letter.lower()
print("count vowel a :",words.count("a"))
print("count vowel e :",words.count("e"))
print("count vowel i :",words.count("i"))
print("count vowel o :",words.count("o"))
print("count vowel u :",words.count("u"))


print("="*30)
