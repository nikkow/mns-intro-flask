from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the Home Page!"

@app.route("/produits/<int:productid>")
def products(productid):
    selected_store = request.args.get('store')

    product_from_db = {
        "id": productid,
        "name": "Sample Product",
        "price": 19.40,
        "description": "This is a sample product description."
    }

    if not selected_store:
        return "Error: 'store' query parameter is required."

    return render_template("produit.html", product=product_from_db, store=selected_store)

if __name__ == "__main__":
    app.run(debug=True)