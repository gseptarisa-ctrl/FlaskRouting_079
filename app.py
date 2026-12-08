from flask import Flask, render_template, redirect, url_for, request

app = Flask(_name_)

@app.route('/success/<name>')
def success(name):
    return 'Welcome %s' % name

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return redirect(url_for('success', name=user))
    else:
        return render_template('login.html')

if _name_ == '_main_':
    app.run(debug=True)