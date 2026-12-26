from flask import Flask, redirect, url_for
 

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Welcome</h1>"
@app.route('/about')
def about():
    return "<p>I hope after this course , i will able to build web app</p>"

#day2=====================================================================
#import redirect, url_for
@app.route('/user/<user_name>')

def show(user_name):
    return f"Your User name is{user_name}"

@app.route('/post/<int:post_id>/')

def showpost(post_id):
    return f"post id #{post_id}"
#day2 conpect2:

@app.route('/admin')
def admin():
    return "welcome to Admin Dashboard"

@app.route('/guest/<guest_name>')
def guest(guest_name):
    return f"Hii..{guest_name}<br> you are in guest login"

@app.route('/login_check/<login>')
def check(login):
    if login == 'admin':
        return redirect(url_for('admin'))
    else:
        return redirect(url_for('guest',guest_name=login))

if __name__ == "__main__":
    app.run(debug=True)
