from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)


client = MongoClient(
    'mongodb+srv://vu241fa04b08_db_user:12345678910@cluster0.pow5bf3.mongodb.net/?appName=Cluster0'
)

print("DB connected")

db = client["ecommerce-db"]


user_collection = db["users"]
product_collection = db["products"]
cart_collection = db["carts"]
order_collection = db["orders"]


@app.route('/')
def home():
    return "Welcome to E-Commerce "



@app.route('/users', methods=["GET"])
def get_users():
    users = []

    for user in user_collection.find():
        user["_id"] = str(user["_id"])
        users.append(user)

    return jsonify(users)



@app.route('/users', methods=["POST"])
def add_user():
    data = request.get_json()

    user = {
        "name": data.get("name"),
        "email": data.get("email")
    }

    user_collection.insert_one(user)

    return jsonify({"message": "User added successfully"})



@app.route('/users/<id>', methods=["GET"])
def get_user(id):

    user = user_collection.find_one({"_id": ObjectId(id)})

    if user:
        user["_id"] = str(user["_id"])
        return jsonify(user)

    return jsonify({"message": "User not found"})



@app.route('/users/<id>', methods=["PUT"])
def update_user(id):

    data = request.get_json()

    updated_data = {
        "name": data.get("name"),
        "email": data.get("email")
    }

    user_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_data}
    )

    return jsonify({"message": "User updated successfully"})


@app.route('/users/<id>', methods=["DELETE"])
def delete_user(id):

    user_collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "User deleted successfully"})




@app.route('/products', methods=["GET"])
def get_products():

    products = []

    for product in product_collection.find():
        product["_id"] = str(product["_id"])
        products.append(product)

    return jsonify(products)


@app.route('/products', methods=["POST"])
def add_product():

    data = request.get_json()

    product = {
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category")
    }

    product_collection.insert_one(product)

    return jsonify({"message": "Product added successfully"})


@app.route('/products/<id>', methods=["GET"])
def get_product(id):

    product = product_collection.find_one({"_id": ObjectId(id)})

    if product:
        product["_id"] = str(product["_id"])
        return jsonify(product)

    return jsonify({"message": "Product not found"})



@app.route('/products/<id>', methods=["PUT"])
def update_product(id):

    data = request.get_json()

    updated_product = {
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category")
    }

    product_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_product}
    )

    return jsonify({"message": "Product updated successfully"})


@app.route('/products/<id>', methods=["DELETE"])
def delete_product(id):

    product_collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "Product deleted successfully"})


@app.route('/carts', methods=["GET"])
def get_cart():

    carts = []

    for cart in cart_collection.find():
        cart["_id"] = str(cart["_id"])
        carts.append(cart)

    return jsonify(carts)


@app.route('/carts', methods=[  "POST"])
def add_cart():

    data = request.get_json()

    cart = {
        "user_id": data.get("user_id"),
        "product_name": data.get("product_name"),
        "quantity": data.get("quantity")
    }

    cart_collection.insert_one(cart)

    return jsonify({"message": "Item added to cart"})



@app.route('/carts/<id>', methods=["DELETE"])
def delete_cart(id):

    cart_collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "Cart item deleted"})



@app.route('/orders', methods=["GET"])
def get_orders():

    orders = []

    for order in order_collection.find():
        order["_id"] = str(order["_id"])
        orders.append(order)

    return jsonify(orders)


@app.route('/orders', methods=["POST"])
def create_order():

    data = request.get_json()

    order = {
        "user_id": data.get("user_id"),
        "product_name": data.get("product_name"),
        "quantity": data.get("quantity"),
        "total_price": data.get("total_price"),
        "status": "Placed"
    }

    order_collection.insert_one(order)

    return jsonify({"message": "Order placed successfully"})


@app.route('/orders/<id>', methods=["PUT"])
def update_order(id):

    data = request.get_json()

    order_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"status": data.get("status")}}
    )

    return jsonify({"message": "Order updated successfully"})


@app.route('/orders/<id>', methods=["DELETE"])
def delete_order(id):

    order_collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "Order deleted successfully"})



@app.errorhandler(404)
def unavailable_page(error):
    return jsonify({
        "message": "Sorry this page is not available"
    })




if __name__ == "__main__":
    app.run(debug=True)