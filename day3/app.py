from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    user = "Sabari"
    premium_status = True
    return render_template('home.html', username = user, is_premium=premium_status)


@app.route('/projects')
def projects():
    # List of project dictionaries sent to projects.html
    my_projects = [
        {"name": "Portfolio Site", "description": "Built using Jinja2 templates and CSS."},
        {"name": "To-Do List App", "description": "CRUD web application with SQLite database."},
        {"name": "REST API", "description": "JSON backend built for mobile clients."}
    ]
    return render_template('projects.html', project_list=my_projects)

@app.route('/about')
def about():
    list = ["Data Science","Full stack","AI & ML"]
    return render_template('about.html', skills = list)


if __name__ == '__main__':
    app.run(debug=True)