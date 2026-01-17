# E-Commerce System (Console Based)

products = {
    1: {"name": "Laptop", "price": 55000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Headphones", "price": 2500},
    4: {"name": "Keyboard", "price": 1500},
    5: {"name": "Mouse", "price": 800}
}

cart = {}

def view_products():
    print("\n--- Product Catalog ---")
    print("ID\tProduct\t\tPrice")
    for pid, details in products.items():
        print(f"{pid}\t{details['name']}\t\tRs.{details['price']}")

def add_to_cart():
    view_products()
    pid = int(input("Enter Product ID to add: "))
    qty = int(input("Enter Quantity: "))
    
    if pid in products:
        if pid in cart:
            cart[pid] += qty
        else:
            cart[pid] = qty
        print("✅ Product added to cart")
    else:
        print("❌ Invalid Product ID")

def view_cart():
    if not cart:
        print("\n🛒 Cart is empty")
        return
    
    print("\n--- Your Cart ---")
    total = 0
    print("Product\tQuantity\tPrice")
    for pid, qty in cart.items():
        price = products[pid]["price"] * qty
        total += price
        print(f"{products[pid]['name']}\t{qty}\t\tRs.{price}")
    print("Total Amount: Rs.", total)

def remove_from_cart():
    view_cart()
    pid = int(input("Enter Product ID to remove: "))
    if pid in cart:
        del cart[pid]
        print("✅ Product removed from cart")
    else:
        print("❌ Product not found in cart")

def place_order():
    if not cart:
        print("🛒 Cart is empty. Cannot place order.")
        return
    
    view_cart()
    print("\n🎉 Order placed successfully!")
    print("Thank you for shopping with us 😊")
    cart.clear()

# Main Menu
while True:
    print("\n====== E-Commerce System ======")
    print("1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Remove from Cart")
    print("5. Place Order")
    print("6. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        view_products()
    elif choice == 2:
        add_to_cart()
    elif choice == 3:
        view_cart()
    elif choice == 4:
        remove_from_cart()
    elif choice == 5:
        place_order()
    elif choice == 6:
        print("👋 Exiting E-Commerce System")
        break
    else:
        print("❌ Invalid choice")
