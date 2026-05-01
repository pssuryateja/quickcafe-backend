from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json, os, uuid
from datetime import datetime

app = FastAPI(title="Quick Cafe API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ORDERS_FILE = "orders.json"

def load_orders():
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE) as f:
            return json.load(f)
    return []

def save_orders(orders):
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f, indent=2)

PRODUCTS = [
    # ── Beverages ──
    {"id": "bev01", "name": "Masala Chai", "price": 20, "category": "Tea & Coffee", "veg": True},
    {"id": "bev02", "name": "Ginger Chai", "price": 20, "category": "Tea & Coffee", "veg": True},
    {"id": "bev03", "name": "Filter Coffee", "price": 25, "category": "Tea & Coffee", "veg": True},
    {"id": "bev04", "name": "Cappuccino", "price": 80, "category": "Tea & Coffee", "veg": True},
    {"id": "bev05", "name": "Latte", "price": 90, "category": "Tea & Coffee", "veg": True},
    {"id": "bev06", "name": "Cold Coffee", "price": 80, "category": "Tea & Coffee", "veg": True},
    {"id": "bev07", "name": "Chocolate Milkshake", "price": 120, "category": "Milkshakes", "veg": True},
    {"id": "bev08", "name": "Strawberry Milkshake", "price": 120, "category": "Milkshakes", "veg": True},
    {"id": "bev09", "name": "Vanilla Milkshake", "price": 110, "category": "Milkshakes", "veg": True},
    {"id": "bev10", "name": "Mango Milkshake", "price": 120, "category": "Milkshakes", "veg": True},
    {"id": "bev11", "name": "Oreo Thickshake", "price": 150, "category": "Thickshakes", "veg": True},
    {"id": "bev12", "name": "KitKat Thickshake", "price": 160, "category": "Thickshakes", "veg": True},
    {"id": "bev13", "name": "Nutella Thickshake", "price": 160, "category": "Thickshakes", "veg": True},
    {"id": "bev14", "name": "Fresh Mango Juice", "price": 80, "category": "Fresh Juices", "veg": True},
    {"id": "bev15", "name": "Fresh Orange Juice", "price": 70, "category": "Fresh Juices", "veg": True},
    {"id": "bev16", "name": "Watermelon Juice", "price": 60, "category": "Fresh Juices", "veg": True},
    {"id": "bev17", "name": "Mixed Fruit Juice", "price": 90, "category": "Fresh Juices", "veg": True},
    {"id": "bev18", "name": "Pineapple Juice", "price": 70, "category": "Fresh Juices", "veg": True},
    {"id": "bev19", "name": "Water Bottle (500ml)", "price": 20, "category": "Water", "veg": True},
    {"id": "bev20", "name": "Water Bottle (1L)", "price": 30, "category": "Water", "veg": True},

    # ── Burgers ──
    {"id": "brg01", "name": "Veg Burger", "price": 80, "category": "Burgers", "veg": True},
    {"id": "brg02", "name": "Paneer Burger", "price": 100, "category": "Burgers", "veg": True},
    {"id": "brg03", "name": "Aloo Tikki Burger", "price": 70, "category": "Burgers", "veg": True},
    {"id": "brg04", "name": "Mushroom Burger", "price": 110, "category": "Burgers", "veg": True},
    {"id": "brg05", "name": "Chicken Burger", "price": 120, "category": "Burgers", "veg": False},
    {"id": "brg06", "name": "Crispy Chicken Burger", "price": 130, "category": "Burgers", "veg": False},
    {"id": "brg07", "name": "Spicy Chicken Burger", "price": 130, "category": "Burgers", "veg": False},
    {"id": "brg08", "name": "Double Chicken Burger", "price": 160, "category": "Burgers", "veg": False},
    {"id": "brg09", "name": "Egg Burger", "price": 90, "category": "Burgers", "veg": False},
    {"id": "brg10", "name": "Mutton Burger", "price": 150, "category": "Burgers", "veg": False},

    # ── Pizza ──
    {"id": "piz01", "name": "Margherita Pizza", "price": 180, "category": "Pizza", "veg": True},
    {"id": "piz02", "name": "Paneer Tikka Pizza", "price": 220, "category": "Pizza", "veg": True},
    {"id": "piz03", "name": "Veg Supreme Pizza", "price": 240, "category": "Pizza", "veg": True},
    {"id": "piz04", "name": "Mushroom Pizza", "price": 210, "category": "Pizza", "veg": True},
    {"id": "piz05", "name": "Corn & Capsicum Pizza", "price": 200, "category": "Pizza", "veg": True},
    {"id": "piz06", "name": "Chicken Tikka Pizza", "price": 260, "category": "Pizza", "veg": False},
    {"id": "piz07", "name": "Chicken BBQ Pizza", "price": 270, "category": "Pizza", "veg": False},
    {"id": "piz08", "name": "Chicken Supreme Pizza", "price": 280, "category": "Pizza", "veg": False},
    {"id": "piz09", "name": "Mutton Pizza", "price": 290, "category": "Pizza", "veg": False},
    {"id": "piz10", "name": "Egg Pizza", "price": 230, "category": "Pizza", "veg": False},

    # ── Rolls ──
    {"id": "rol01", "name": "Paneer Roll", "price": 90, "category": "Rolls", "veg": True},
    {"id": "rol02", "name": "Veg Roll", "price": 70, "category": "Rolls", "veg": True},
    {"id": "rol03", "name": "Egg Roll", "price": 80, "category": "Rolls", "veg": False},
    {"id": "rol04", "name": "Double Egg Roll", "price": 100, "category": "Rolls", "veg": False},
    {"id": "rol05", "name": "Chicken Roll", "price": 110, "category": "Rolls", "veg": False},
    {"id": "rol06", "name": "Spicy Chicken Roll", "price": 120, "category": "Rolls", "veg": False},
    {"id": "rol07", "name": "Mutton Roll", "price": 140, "category": "Rolls", "veg": False},
    {"id": "rol08", "name": "Seekh Kebab Roll", "price": 130, "category": "Rolls", "veg": False},

    # ── Shawarma ──
    {"id": "shw01", "name": "Chicken Shawarma", "price": 120, "category": "Shawarma", "veg": False},
    {"id": "shw02", "name": "Chicken Shawarma (Plate)", "price": 160, "category": "Shawarma", "veg": False},
    {"id": "shw03", "name": "Mutton Shawarma", "price": 150, "category": "Shawarma", "veg": False},
    {"id": "shw04", "name": "Paneer Shawarma", "price": 120, "category": "Shawarma", "veg": True},
    {"id": "shw05", "name": "Veg Shawarma", "price": 100, "category": "Shawarma", "veg": True},
    {"id": "shw06", "name": "Chicken Shawarma Box", "price": 200, "category": "Shawarma", "veg": False},

    # ── Fast Food ──
    {"id": "ff01", "name": "Pani Puri (6 pcs)", "price": 40, "category": "Fast Food", "veg": True},
    {"id": "ff02", "name": "Bhel Puri", "price": 50, "category": "Fast Food", "veg": True},
    {"id": "ff03", "name": "Sev Puri", "price": 50, "category": "Fast Food", "veg": True},
    {"id": "ff04", "name": "Dahi Puri", "price": 60, "category": "Fast Food", "veg": True},
    {"id": "ff05", "name": "Veg Momos (6 pcs)", "price": 80, "category": "Fast Food", "veg": True},
    {"id": "ff06", "name": "Chicken Momos (6 pcs)", "price": 100, "category": "Fast Food", "veg": False},
    {"id": "ff07", "name": "Fried Momos", "price": 100, "category": "Fast Food", "veg": True},
    {"id": "ff08", "name": "Veg Noodles", "price": 90, "category": "Fast Food", "veg": True},
    {"id": "ff09", "name": "Chicken Noodles", "price": 120, "category": "Fast Food", "veg": False},
    {"id": "ff10", "name": "Egg Noodles", "price": 100, "category": "Fast Food", "veg": False},
    {"id": "ff11", "name": "Veg Fried Rice", "price": 100, "category": "Fast Food", "veg": True},
    {"id": "ff12", "name": "Egg Fried Rice", "price": 120, "category": "Fast Food", "veg": False},
    {"id": "ff13", "name": "Chicken Fried Rice", "price": 140, "category": "Fast Food", "veg": False},
    {"id": "ff14", "name": "Samosa (2 pcs)", "price": 30, "category": "Fast Food", "veg": True},
    {"id": "ff15", "name": "French Fries", "price": 80, "category": "Fast Food", "veg": True},

    # ── Biryani ──
    {"id": "bir01", "name": "Veg Biryani", "price": 150, "category": "Biryani", "veg": True},
    {"id": "bir02", "name": "Paneer Biryani", "price": 180, "category": "Biryani", "veg": True},
    {"id": "bir03", "name": "Mushroom Biryani", "price": 170, "category": "Biryani", "veg": True},
    {"id": "bir04", "name": "Chicken Biryani", "price": 200, "category": "Biryani", "veg": False},
    {"id": "bir05", "name": "Chicken Dum Biryani", "price": 220, "category": "Biryani", "veg": False},
    {"id": "bir06", "name": "Mutton Biryani", "price": 260, "category": "Biryani", "veg": False},
    {"id": "bir07", "name": "Egg Biryani", "price": 180, "category": "Biryani", "veg": False},
    {"id": "bir08", "name": "Prawn Biryani", "price": 280, "category": "Biryani", "veg": False},
    {"id": "bir09", "name": "Fish Biryani", "price": 250, "category": "Biryani", "veg": False},
    {"id": "bir10", "name": "Family Biryani (Chicken)", "price": 450, "category": "Biryani", "veg": False},

    # ── Tiffins ──
    {"id": "tif01", "name": "Idly (2 pcs)", "price": 30, "category": "Tiffins", "veg": True},
    {"id": "tif02", "name": "Idly (4 pcs)", "price": 50, "category": "Tiffins", "veg": True},
    {"id": "tif03", "name": "Medu Vada (2 pcs)", "price": 40, "category": "Tiffins", "veg": True},
    {"id": "tif04", "name": "Puri Bhaji (3 pcs)", "price": 60, "category": "Tiffins", "veg": True},
    {"id": "tif05", "name": "Plain Dosa", "price": 60, "category": "Tiffins", "veg": True},
    {"id": "tif06", "name": "Masala Dosa", "price": 80, "category": "Tiffins", "veg": True},
    {"id": "tif07", "name": "Onion Dosa", "price": 70, "category": "Tiffins", "veg": True},
    {"id": "tif08", "name": "Rava Dosa", "price": 90, "category": "Tiffins", "veg": True},
    {"id": "tif09", "name": "Set Dosa (3 pcs)", "price": 70, "category": "Tiffins", "veg": True},
    {"id": "tif10", "name": "Bonda (2 pcs)", "price": 30, "category": "Tiffins", "veg": True},
    {"id": "tif11", "name": "Upma", "price": 50, "category": "Tiffins", "veg": True},
    {"id": "tif12", "name": "Poha", "price": 50, "category": "Tiffins", "veg": True},
    {"id": "tif13", "name": "Uttapam", "price": 80, "category": "Tiffins", "veg": True},
    {"id": "tif14", "name": "Idly Vada Combo", "price": 70, "category": "Tiffins", "veg": True},

    # ── North Indian ──
    {"id": "ni01", "name": "Chapathi (2 pcs)", "price": 40, "category": "North Indian", "veg": True},
    {"id": "ni02", "name": "Parota (2 pcs)", "price": 50, "category": "North Indian", "veg": True},
    {"id": "ni03", "name": "Butter Naan", "price": 40, "category": "North Indian", "veg": True},
    {"id": "ni04", "name": "Garlic Naan", "price": 50, "category": "North Indian", "veg": True},
    {"id": "ni05", "name": "Paneer Butter Masala", "price": 160, "category": "North Indian", "veg": True},
    {"id": "ni06", "name": "Dal Makhani", "price": 130, "category": "North Indian", "veg": True},
    {"id": "ni07", "name": "Palak Paneer", "price": 150, "category": "North Indian", "veg": True},
    {"id": "ni08", "name": "Chicken Curry", "price": 180, "category": "North Indian", "veg": False},
    {"id": "ni09", "name": "Butter Chicken", "price": 200, "category": "North Indian", "veg": False},
    {"id": "ni10", "name": "Mutton Curry", "price": 220, "category": "North Indian", "veg": False},
    {"id": "ni11", "name": "Egg Curry", "price": 120, "category": "North Indian", "veg": False},
    {"id": "ni12", "name": "Chapathi + Curry Combo", "price": 100, "category": "North Indian", "veg": True},
]

class OrderItem(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    price: float

class Order(BaseModel):
    customer_name: str
    customer_phone: str
    customer_address: str
    order_type: str
    items: List[OrderItem]
    subtotal: float
    tax: float
    delivery_charge: float
    total_amount: float
    notes: Optional[str] = ""

class OrderStatus(BaseModel):
    status: str

@app.get("/")
def root():
    return {"message": "Quick Cafe API Running"}

@app.get("/products")
def get_products(category: Optional[str] = None, search: Optional[str] = None, veg: Optional[bool] = None):
    products = PRODUCTS
    if category:
        products = [p for p in products if p["category"].lower() == category.lower()]
    if search:
        products = [p for p in products if search.lower() in p["name"].lower()]
    if veg is not None:
        products = [p for p in products if p["veg"] == veg]
    return {"products": products}

@app.get("/products/{product_id}")
def get_product(product_id: str):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

@app.get("/categories")
def get_categories():
    cats = list(set(p["category"] for p in PRODUCTS))
    return {"categories": sorted(cats)}

@app.post("/orders")
def create_order(order: Order):
    orders = load_orders()
    new_order = {
        "id": str(uuid.uuid4())[:8].upper(),
        "customer_name": order.customer_name,
        "customer_phone": order.customer_phone,
        "customer_address": order.customer_address,
        "order_type": order.order_type,
        "items": [item.dict() for item in order.items],
        "subtotal": order.subtotal,
        "tax": order.tax,
        "delivery_charge": order.delivery_charge,
        "total_amount": order.total_amount,
        "notes": order.notes,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
    }
    orders.append(new_order)
    save_orders(orders)
    return {"success": True, "order_id": new_order["id"]}

@app.get("/orders")
def get_orders(status: Optional[str] = None):
    orders = load_orders()
    if status:
        orders = [o for o in orders if o["status"] == status]
    return {"orders": sorted(orders, key=lambda x: x["created_at"], reverse=True)}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    orders = load_orders()
    for o in orders:
        if o["id"] == order_id:
            return o
    raise HTTPException(status_code=404, detail="Order not found")

@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, update: OrderStatus):
    orders = load_orders()
    for o in orders:
        if o["id"] == order_id:
            o["status"] = update.status
            o["updated_at"] = datetime.now().isoformat()
            save_orders(orders)
            return {"success": True}
    raise HTTPException(status_code=404, detail="Order not found")

@app.delete("/orders/{order_id}")
def delete_order(order_id: str):
    orders = load_orders()
    orders = [o for o in orders if o["id"] != order_id]
    save_orders(orders)
    return {"success": True}
