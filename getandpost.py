# from flask import Flask, request

# app = Flask(__name__)

# @app.route('/login',methods = ['GET','POST'])
# def login():
#     if request.method == "POST":
#         return "Processing detais"
#     else:
#         return "Displaying Login form"

# if __name__ == "__main__":
#     app.run(debug=True)




from flask import Flask, request

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        return f"Welcome {username}"

    return '''
        <form method="POST">
            <input type="text" name="username"
                   placeholder="Enter username">

            <input type="password" name="password"
                   placeholder="Enter password">

            <button type="submit">Login</button>
        </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)