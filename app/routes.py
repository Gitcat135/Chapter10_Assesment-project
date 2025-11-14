from app import app, db
from app.models import User
from flask import render_template, redirect, flash, url_for
from flask_login import login_user, logout_user, login_required
from app.forms import RegisterForm, AddproductForm, LoginForm


@app.route('/')
@app.route('/prince_prop')
@login_required
def prince_prop():
    """prince_prop URL"""
    return render_template('prince_prop.html', title='Properties Page')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Register URL"""
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash(f'You have been Registerd.')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login URL"""
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        flash (f'Welcome {form.username.data}')
        return redirect(url_for('prince_prop'))
    return render_template('login.html', title='Login', form=form)

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))