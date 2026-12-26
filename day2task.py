from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/home')
def home():
    return "home page /product/"

@app.route('/product/<int:item_id>')
def product(item_id):
    if item_id > 0:
        return "Product id : X"

    else:
        return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)