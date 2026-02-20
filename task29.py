item={"Bread":45,"Butter":150,"Jam":200,"Toast":80,"Cheese":250}
cart={}
print("The Menu card")
print("-"*15)
for (k,v) in item.items():
    print(k," - ",v)
print("*"*25)
print(''' choices number with details
1.Add items into cart
2.Update items into cart
3.Delete items from cart
4.View items in cart
5.Exit and print Bill ''')
print("*"*25)

def additem():
    itemname=input("enter the item name :")
    if itemname in item.keys():
        quantity=int(input("enter the quantity :"))
        cart[itemname]=quantity
        print(cart)
    else:
        print("Enter the correct product in menu")

def updateitem():
    itemname=input("enter the item name :")    
    if itemname in cart.keys():
        newquantity=int(input("enter the quantity want to update :"))
        cart[itemname]=newquantity
        print(cart)
    else:
        print("the item is not in cart")

def deleteitem():
    itemname=input("enter the item name :")
    if itemname in cart.keys():
        cart.pop(itemname)
        print(cart)
    else:
        print("the item is not in cart")

def viewitem():
    print("Product", " Quantity ")
    for j,k in cart.items():
        print(j," ",k)

def showbill():
    total=0
    print("Product", "Quantity" ,"Price" , "Total price")
    for j,k in cart.items():
        print(j," | ",k ," | ",item[j]," | ", k*item[j])
        total+=k*item[j]
    print("the total price :",total)
        

choice=int(input("Enter the choice number : "))

while choice!=6:
    if(choice==1):
        print("Add items")
        additem()
    elif(choice==2):
        print("Update items")
        updateitem()
    elif(choice==3):
        print("Delete item")
        deleteitem()
    elif(choice==4):
        print("View the cart")
        viewitem()
    elif(choice==5):
        print("show Bill")
        showbill()
    else:
        print("enter correct choice")
    choice=int(input("Enter the choice number : "))
 


