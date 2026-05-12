from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

categories = ["All", "Accessories", "Clothing", "Home"]

products = [
    {
        "id": 1,
        "name": "Classic Leather Backpack",
        "price": 79.00,
        "category": "Accessories",
        "image": "product1.jpg",
        "images": ["product1.jpg", "product2.jpg", "banner.jpg"],
        "rating": 4.8,
        "reviews": [
            {"name": "Mia", "rating": 5, "comment": "Solid build and looks great."},
            {"name": "Noah", "rating": 4, "comment": "Fast delivery and quality material."},
        ],
        "description": "A durable leather backpack with padded straps and a laptop sleeve. Perfect for daily commute and travel.",
        "details": ["Premium full-grain leather", "Padded interior sleeve", "Adjustable shoulder straps", "Water-resistant finish"],
        "stock": 6,
        "sku": "LB-1001",
        "related": [2],
    },
    {
        "id": 2,
        "name": "Minimalist Canvas Tote",
        "price": 39.99,
        "category": "Accessories",
        "image": "product2.jpg",
        "images": ["product2.jpg", "banner.jpg", "product1.jpg"],
        "rating": 4.5,
        "reviews": [
            {"name": "Emma", "rating": 5, "comment": "Lightweight and stylish."},
            {"name": "Liam", "rating": 4, "comment": "Great for everyday errands."},
        ],
        "description": "A spacious canvas tote with reinforced handles and a modern silhouette. Ideal for shopping, work, or weekends out.",
        "details": ["100% cotton canvas", "Reinforced seams", "Interior pocket", "Machine washable"],
        "stock": 3,
        "sku": "CT-2022",
        "related": [1, 3],
    },
    {
        "id": 3,
        "name": "Everyday Knit Sweatshirt",
        "price": 54.99,
        "category": "Clothing",
        "image": "product3.jpg",
        "images": ["product3.jpg", "product4.jpg", "banner.jpg"],
        "rating": 4.7,
        "reviews": [
            {"name": "Ava", "rating": 5, "comment": "Super cozy and fits perfectly."},
            {"name": "Ethan", "rating": 4, "comment": "Great quality for the price."},
        ],
        "description": "A soft knit sweatshirt that keeps you warm without being bulky. Perfect for layering on cooler days.",
        "details": ["Brushed cotton blend", "Relaxed silhouette", "Ribbed cuffs and hem", "Machine washable"],
        "stock": 8,
        "sku": "KS-3040",
        "related": [2, 4],
    },
    {
        "id": 4,
        "name": "Slim Fit Chambray Shirt",
        "price": 62.00,
        "category": "Clothing",
        "image": "product4.jpg",
        "images": ["product4.jpg", "product3.jpg", "banner.jpg"],
        "rating": 4.6,
        "reviews": [
            {"name": "Sophia", "rating": 5, "comment": "Looks sharp and feels breathable."},
            {"name": "Mason", "rating": 4, "comment": "Excellent fit for casual office wear."},
        ],
        "description": "A modern chambray shirt with a slim cut. Ideal for date night or a polished everyday look.",
        "details": ["Lightweight chambray fabric", "Button-down collar", "Tailored fit", "Easy wash and wear"],
        "stock": 5,
        "sku": "CS-5187",
        "related": [3],
    },
    {
        "id": 5,
        "name": "Textured Ceramic Vase",
        "price": 34.99,
        "category": "Home",
        "image": "product5.jpg",
        "images": ["product5.jpg", "product6.jpg", "banner.jpg"],
        "rating": 4.7,
        "reviews": [
            {"name": "Olivia", "rating": 5, "comment": "Elegant and perfect for my living room."},
            {"name": "Lucas", "rating": 4, "comment": "Nice weight and texture."},
        ],
        "description": "A stoneware vase with soft texture and modern shape. Adds a refined touch to shelves, tables, or entryways.",
        "details": ["Stoneware construction", "Matte glaze finish", "Wide base for stability", "Hand wash recommended"],
        "stock": 12,
        "sku": "HV-3010",
        "related": [6],
    },
    {
        "id": 6,
        "name": "Nordic Linen Throw Pillow",
        "price": 24.99,
        "category": "Home",
        "image": "product6.jpg",
        "images": ["product6.jpg", "product5.jpg", "banner.jpg"],
        "rating": 4.8,
        "reviews": [
            {"name": "Isabella", "rating": 5, "comment": "Soft, cozy, and looks great on our sofa."},
            {"name": "Ethan", "rating": 4, "comment": "Nice texture and color palette."},
        ],
        "description": "An understated linen throw pillow with premium filling. Perfect for adding warmth and style to any room.",
        "details": ["100% linen cover", "Removable cover", "Premium hypoallergenic fill", "Machine washable cover"],
        "stock": 17,
        "sku": "HP-4021",
        "related": [5],
    },
]

users = []
cart = []

@app.context_processor
def inject_globals():
    return {"categories": categories, "selected_category": "all", "query": ""}


def get_related_products(product):
    return [p for p in products if p["id"] in product.get("related", [])]


@app.route("/")
def index():
    section_title = "Shop the Collection"
    return render_template("index.html", products=products, section_title=section_title)


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "all").strip().lower()
    filtered = products
    if category != "all":
        filtered = [p for p in filtered if p["category"].lower() == category]
    if query:
        filtered = [
            p for p in filtered
            if query.lower() in p["name"].lower() or query.lower() in p["description"].lower()
        ]
        section_title = f"Search results for “{query}”"
    else:
        section_title = "Search results"
    return render_template(
        "index.html",
        products=filtered,
        selected_category=category,
        query=query,
        section_title=section_title,
    )


@app.route("/product/<int:product_id>")
def product(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    related = get_related_products(item) if item else []
    return render_template("product.html", product=item, related_products=related)


@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    if item:
        cart.append(item)
    return redirect(url_for("cart_view"))


@app.route("/cart")
def cart_view():
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)


@app.route("/login", methods=["GET", "POST"])
def login():
    error_message = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            error_message = "Please enter both email and password."
        else:
            user = next((u for u in users if u["email"] == email and u["password"] == password), None)
            if user:
                return redirect(url_for("index"))
            error_message = "Invalid email or password."

    return render_template("login.html", error_message=error_message)


@app.route("/register", methods=["GET", "POST"])
def register():
    registration_success = False
    error_message = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            error_message = "Please fill in all fields."
        elif any(user["email"] == email for user in users):
            error_message = "That email is already registered. Please log in."
        else:
            users.append({"name": name, "email": email, "password": password})
            registration_success = True

    return render_template(
        "register.html",
        registration_success=registration_success,
        error_message=error_message,
    )


@app.route("/checkout")
def checkout():
    total = sum(item["price"] for item in cart)
    return render_template("checkout.html", cart=cart, total=total)


if __name__ == "__main__":
    app.run(debug=True)
