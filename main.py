from pyscript import display
#Restaurant Ordering System using Python Data Types

#String Data Type
restaurant_name = "kopiko ni kob"
owner_name = "Jakob Estapia"

#Interger Data Type
year_since = 2025

#Float Data type
tax_rate = 0.08

#Boolean Data Type
has_delivery = True
is_dine_in = True
is_takeout = False

#List Data Type
product_names = ["Garlic Bread", "Truffle Pasta", "Carbonara"]
beverages = ["Matcha Latte", "Ube Latte"]

#Tuple Data Types
business_hours = ("9:00 AM", "10:00 PM")

#Dictionary Data Types
menu = {
    "Garlic Bread": 50.00,
    "Truffle Pasta": 270.00,
    "Carbonara":180.00,
    "Matcha Latte": 160.00,
    "Ube Latte": 140.00
}

#Set Data Types
Common_Allergens = {"nuts", "dairy","gluten"}

#Displaying Resturant Information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="Owner")
display(f"Since {year_since}", target="Since")
display(f"Menu Pricelist", target="heading1")

#Displaying menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Garlic Bread']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['Truffle Pasta']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Carbonara']:.2f}", target="price3")
display(product_names[0], target="prod4")
display(f"₱{beverages['Matcha Latte']:.2f}", target="price4")
display(product_names[1], target="prod5")
display(f"₱{beverages['Ube Latte']:.2f}", target="price5")

#Display additional information
display(f"Open {business_hours[0]} - {business_hours[1]}", target="openingHours")

#Display Order type
display(f"Dine-in Avaiable", target="orderingType")