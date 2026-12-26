from flask import Flask, redirect, url_for, request

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return """
    <h1>Day 2: Dynamic Routing</h1>
    <ul>
        <li>Try visiting: <code>/user/Alex</code></li>
        <li>Try visiting: <code>/post/101</code></li>
        <li>Try visiting: <code>/login-check/admin</code></li>
        <li>Try visiting: <code>/login-check/guestuser</code></li>
    </ul>
    """

# Dynamic String Route
@app.route('/user/<username>')
def show_user(username):
    return f"<h1>User Profile</h1><p>Welcome back, <b>{username}</b>!</p>"

# Dynamic Integer Route with Converter
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f"<h1>Article #{post_id}</h1><p>Displaying contents for post ID: {post_id}</p>"

# Redirect Demo Routes
@app.route('/admin')
def admin_panel():
    return "<h1>Admin Panel</h1><p>Access Granted.</p>"

@app.route('/guest/<guest_name>')
def guest_panel(guest_name):
    return f"<h1>Guest Panel</h1><p>Welcome, guest <b>{guest_name}</b>.</p>"

@app.route('/login-check/<name>')
def login_check(name):
    if name.lower() == 'admin':
        return redirect(url_for('admin_panel'))
    else:
        return redirect(url_for('guest_panel', guest_name=name))

if __name__ == '__main__':
    app.run(debug=True)