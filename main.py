from pyscript import display
# Restaurant Order System using Python Data Types

# string
restaurant_name = "Ant's Fast Food"
owner_name = "Antonio Taguibao"

# int
year_since = 2013

# float
tax_rate = 0.08  # 8% tax

# bool
has_delivery = True
is_dine_in = True
is_takeaway = True

# list
product_names = ["Cheeseburger", "Chicken Nuggets", "French Fries"]
beverages = ["Coke Zero", "Sprite"]

# tuples
business_hours = ("9:00 AM", "10:30 PM")

# dict
menu = {
    "Cheeseburger": 60.00,
    "Chicken Nuggets": 63.00,
    "French Fries": 50.00,
    "Coke Zero": 25.00,
    "Sprite": 20.00
}

# Set data type
common_allergens = {"gluten", "dairy", "nuts"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Cheseseburger']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['French Fries']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Chicken Nuggets']:.2f}", target="price3")
display(beverages[0], target="prod4")
display(f"₱{menu['Coke Zero']:.2f}", target="price4")
display(beverages[1], target="prod5")
display(f"₱{menu['Sprite']:.2f}", target="price5")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type
display(f"Dine-in Available", target="orderType")