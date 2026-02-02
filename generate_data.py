import random

base_data = """Product: SmartWatch Pro X
Price: ₹15,999 | Features: Heart rate, GPS, 7-day battery, water resistant 50m
Warranty: 1 year standard, 2 years extended (₹1,999)
Product: Wireless Earbuds Elite
Price: ₹4,999 | Features: ANC, 24-hour battery, Bluetooth 5.2 | Warranty: 6 months
Product: Power Bank Ultra 20000mAh
Price: ₹2,499 | Features: Fast charging 22.5W, USB-C & USB-A | Warranty: 1 year
Return Policy: 7-day no-questions-asked. Refund in 5-7 business days.
Support: Mon-Sat, 9AM-6PM IST | support@techgear.com
"""

adjectives = ["Pro", "Ultra", "Elite", "Max", "Lite", "Prime", "Neo", "X", "Plus", "Advanced", "Slim", "Turbo", "Quantum", "Sonic", "Fusion"]
categories = {
    "Laptop": {"price_range": (30000, 150000), "features": ["16GB RAM", "512GB SSD", "1TB SSD", "Intel i7", "Ryzen 7", "4K Display", "Touchscreen", "Backlit Keyboard", "14-inch", "15.6-inch", "RTX 3060", "USB-C Hub"]},
    "Smartphone": {"price_range": (10000, 100000), "features": ["5G", "120Hz Screen", "50MP Camera", "6000mAh Battery", "OLED Display", "Face Unlock", "Dual Sim", "Waterproof", "Gorilla Glass"]},
    "Headphones": {"price_range": (1000, 20000), "features": ["Noise Cancellation", "Wireless", "Over-ear", "Bass Boost", "30-hour Battery", "Mic included", "Foldable", "Multi-point connection"]},
    "Monitor": {"price_range": (8000, 50000), "features": ["4K", "144Hz", "IPS Panel", "Curved", "HDR10", "USB-C Input", "Built-in Speakers", "Adjustable Stand", "Eye Care"]},
    "Keyboard": {"price_range": (500, 15000), "features": ["Mechanical", "RGB Backlit", "Wireless", "Ergonomic", "Quiet Keys", "Macro Keys", "Aluminum Frame", "Compact 60%"]},
    "Mouse": {"price_range": (300, 8000), "features": ["Wireless", "RGB", "High DPI", "Side Buttons", "Ergonomic Design", "Silent Click", "Bluetooth", "Rechargeable"]},
    "Tablet": {"price_range": (10000, 80000), "features": ["Stylus Support", "10-inch Display", "LTE", "Kids Mode", "Quad Speakers", "Long Battery Life", "Metal Body"]},
    "Camera": {"price_range": (20000, 200000), "features": ["4K Video", "Mirrorless", "DSLR", "Wi-Fi", "Flip Screen", "Image Stabilization", "Weather Sealed", "Low Light Performance"]},
    "Router": {"price_range": (1500, 20000), "features": ["Wi-Fi 6", "Mesh System", "Dual Band", "Gigabit Ports", "Wide Coverage", "Parental Controls", "App Support"]},
    "Speaker": {"price_range": (2000, 40000), "features": ["Bluetooth 5.0", "Waterproof", "360 Sound", "Voice Assistant", "Portable", "Multi-room", "Deep Bass"]}
}

vocab_warranty = ["1 year standard", "2 years extended", "6 months", "3 years limited", "1 year onsite", "Lifetime support"]

def generate_products(n=101):
    products = []
    
    # Keep track of names to ensure distinction
    used_names = set()
    
    attempts = 0
    while len(products) < n and attempts < n * 10:
        cat_name, cat_data = random.choice(list(categories.items()))
        adj1 = random.choice(adjectives)
        adj2 = random.choice(adjectives)
        
        # Ensure name uniqueness
        name = f"{cat_name} {adj1}"
        if random.random() > 0.5:
             name += f" {adj2}"
        
        # Add a random model number sometimes
        if random.random() > 0.7:
             name += f" {random.randint(100, 9000)}"

        if name in used_names:
            attempts += 1
            continue
            
        used_names.add(name)
        
        price = random.randint(cat_data['price_range'][0], cat_data['price_range'][1])
        # Format price nicely
        price_str = f"₹{price:,}"
        
        # Pick 3-4 random features
        feats = random.sample(cat_data['features'], k=random.randint(3, 4))
        feats_str = ", ".join(feats)
        
        warranty = random.choice(vocab_warranty)
        
        entry = (
            f"Product: TechGear {name}\n"
            f"Price: {price_str} | Features: {feats_str}\n"
            f"Warranty: {warranty}"
        )
        products.append(entry)
        
    return products

if __name__ == "__main__":
    generated = generate_products(105) # Generate a few extra to be safe
    
    # Parse base data to just append to it (or overwrite if we want a clean file, but user said 'use the following... and create more')
    # The user request implies the final file should have the base data + 101 new rows.
    
    final_content = base_data.strip() + "\n\n" + "\n\n".join(generated)
    
    with open("product_info.txt", "w") as f:
        f.write(final_content)
    
    print(f"Generated {len(generated)} new products. Total file size: {len(final_content)} bytes.")
