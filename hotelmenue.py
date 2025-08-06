menue = { 'Coffee':30,'Pizza': 50, 'Pasta':60, 'Burger':70,"Salad":80,"Byriane":100}
 
print("Welcome to Python Resturant")
print("Our MENUE is ---")
# print("Coffee:Rs 30\nPizza: Rs 50\nPasta: Rs 60\nBurger:Rs 70\nSalad:Rs 80\nByriane:Rs 100")
for i, price in menue.items():
    print(f"{i}: Rs {price}")
item_1=input("Please place your order--")
item_total=0
if item_1 in menue:
    item_total+=menue[item_1]
    print("Item is added.")
else: print(f"The item {item_1} is not available.")
item_2=input("Do you want to add another item ?(yes/no)")
while (item_2.lower() == "yes"):
    item_3=input()
    if item_3 in menue:
        item_total+=menue[item_3]
        print("Item is added.")
        
    else: print(f"The item {item_3} is not available.")
    item_2=input("Do you want to add another item ?(yes/no)")
print(f"The total bill amount is :-{item_total}")