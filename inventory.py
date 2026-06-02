# inventory project

# dictionary for keys/values
inventory = {
    "laptop": {"price": 999.99, "quantity": 15},
    "mouse": {"price": 29.99, "quantity": 50},
    "monitor": {"price": 199.99, "quantity": 20},
    "charger": {"price": 9.99, "quantity": 30}
    
}

# low stock set
Low_stock = set()
for product in inventory:
    if inventory[product]["quantity"] < 10:
        Low_stock.add(product)







print("="*40)
print(f"{"Inventory":^40}")
print("="*40)

# Display inventory
print(f"\n{"Item:":<13} {"price:":<13} {"quantity:":<13}")
for key, info in inventory.items():
    print(f"\n{key:<13} ${info["price"]:<13} {info["quantity"]:<13} ") 



# calculate total value of each and every product
print("-"*40)
total_value = 0.0 #sets initial value at 0
for key, info in inventory.items():
    product_value = info["price"] * info["quantity"] #calculate the  value of each product 

    print(f"Total value of the {key}{"s:":<7} ${product_value:<8.2f}")

    total_value += product_value #calculate the total value of every product combined

print(f"\nTotal value of all products: ${total_value:.2f}") 

print("-"*40)

# asking for the user to look up a product 
product = input("Look up a product: ")
search = inventory.get(product)
if search: # if the product is found 
    print(f"\n{"price:":<13} {"quantity:":<13}")
    print(f"${search["price"]:<13} {search["quantity"]:<13} ")#displays the product's info

    # asking if the user wants to update the product 
    update = input(f"\nDo you want to update the quantity of this product? ")
    if update == "yes":
        new_quantity = int(input(f"\nEnter the new quantity: ")) #user input
        inventory[product]["quantity"] = new_quantity #substitutes old quantity for new

        if new_quantity < 10: #updates the stock 
            Low_stock.add(product)
        else:
            Low_stock.discard(product)

    

        # displays updated quantity 
        print(f"{"Updated quantity":^40}")
        print(f"\n{"price:":<13} {"quantity:":<13}")
        print(f"${search["price"]:<13} {search["quantity"]:<13} ")
            

        # displays updated inventory
        print("="*40)
        print(f"{"\nUpdated Inventory:":^40}")
        print(f"\n{"Item:":<13} {"price:":<13} {"quantity:":<13}")

        for key, info in inventory.items():
            print(f"\n{key:<13} ${info["price"]:<13} {info["quantity"]:<13}")

        print(f"\nUpdated Low Stock Alerts: ", Low_stock)

    
else:
    print(f"You have entered an invalid product.") #if the product isn't found

