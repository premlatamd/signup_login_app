from flask import Flask, render_template, redirect, url_for, flash, request, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from datetime import datetime, timedelta

from config import Config
from models import db, bcrypt, User
from forms import RegistrationForm, LoginForm, ChangePasswordForm, ForgotPasswordForm, ResetPasswordForm

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["100000 per day", "20000 per hour"],
    storage_uri=app.config['RATELIMIT_STORAGE_URL']
)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_demo_users():
    admin = User.query.filter_by(username='admin').first()
    if admin == None:
        admin = User()
        admin.username = 'admin'
        admin.email = 'admin@demo.com'
        admin.first_name = 'Admin'
        admin.last_name = 'User'
        admin.role = 'admin'
        admin.email_verified = True
        admin.set_password('Admin@123')
        db.session.add(admin)
    
    user = User.query.filter_by(username='user').first()
    if user == None:
        user = User()
        user.username = 'user'
        user.email = 'user@demo.com'
        user.first_name = 'Regular'
        user.last_name = 'User'
        user.role = 'user'
        user.email_verified = True
        user.set_password('User@123')
        db.session.add(user)
    
    db.session.commit()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
@limiter.limit("200 per hour")
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegistrationForm()
    
    if form.validate_on_submit():
        user = User()
        user.username = form.username.data
        user.email = form.email.data.lower()
        user.first_name = form.first_name.data
        user.last_name = form.last_name.data
        user.set_password(form.password.data)
        
        total_users = User.query.count()
        if total_users == 0:
            user.role = 'admin'
            user.email_verified = True
        else:
            if form.role.data == 'admin':
                user.role = 'admin'
            else:
                user.role = 'user'
        
        db.session.add(user)
        db.session.commit()
        
        flash('Account created successfully! You can now login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
@limiter.limit("500 per hour")
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        
        if user == None:
            user = User.query.filter_by(email=form.username.data.lower()).first()
        
        if user:
            if user.is_account_locked():
                time_left = user.account_locked_until - datetime.utcnow()
                minutes = int(time_left.total_seconds() / 60)
                flash(f'Account locked. Try again in {minutes} minutes.', 'danger')
                return render_template('login.html', form=form)
            
            if user.check_password(form.password.data):
                user.failed_login_attempts = 0
                user.account_locked_until = None
                user.last_login = datetime.utcnow()
                db.session.commit()
                
                login_user(user, remember=form.remember_me.data)
                
                if user.role == 'admin':
                    flash(f'Welcome back, Admin {user.first_name}!', 'success')
                else:
                    flash(f'Welcome back, {user.first_name}!', 'success')
                
                next_page = request.args.get('next')
                if next_page:
                    return redirect(next_page)
                return redirect(url_for('dashboard'))
            else:
                user.failed_login_attempts = user.failed_login_attempts + 1
                
                if user.failed_login_attempts >= 5:
                    user.account_locked_until = datetime.utcnow() + timedelta(minutes=30)
                    flash('Too many failed attempts. Account locked for 30 minutes.', 'danger')
                else:
                    attempts_left = 5 - user.failed_login_attempts
                    flash(f'Wrong password. {attempts_left} attempts left.', 'danger')
                
                db.session.commit()
        else:
            flash('User not found.', 'danger')
    
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')


@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')


@app.route('/change-password', methods=['GET', 'POST'])
@login_required
@limiter.limit("1000 per hour")
def change_password():
    form = ChangePasswordForm()
    
    if form.validate_on_submit():
        if current_user.check_password(form.old_password.data):
            current_user.set_password(form.new_password.data)
            db.session.commit()
            flash('Password changed successfully!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Current password is incorrect!', 'danger')
    
    return render_template('change_password.html', form=form)


@app.route('/admin')
@login_required
def admin_panel():
    if current_user.is_admin() == False:
        flash('Access denied. Admins only.', 'danger')
        return redirect(url_for('dashboard'))
    
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin.html', users=users)


@app.route('/admin/user/<int:user_id>/toggle-status', methods=['POST'])
@login_required
def toggle_user_status(user_id):
    if current_user.is_admin() == False:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    user = User.query.get(user_id)
    
    if user.id == current_user.id:
        flash('You cannot disable your own account.', 'danger')
    else:
        if user.is_active:
            user.is_active = False
            status = 'deactivated'
        else:
            user.is_active = True
            status = 'activated'
        
        db.session.commit()
        flash(f'User {user.username} has been {status}.', 'success')
    
    return redirect(url_for('admin_panel'))


@app.route('/admin/user/<int:user_id>/toggle-role', methods=['POST'])
@login_required
def toggle_user_role(user_id):
    if current_user.is_admin() == False:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    user = User.query.get(user_id)
    
    if user.id == current_user.id:
        flash('You cannot change your own role.', 'danger')
    else:
        if user.role == 'admin':
            user.role = 'user'
        else:
            user.role = 'admin'
        
        db.session.commit()
        flash(f'User role changed to {user.role}.', 'success')
    
    return redirect(url_for('admin_panel'))


@app.route('/admin/user/<int:user_id>/delete', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.is_admin() == False:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    user = User.query.get(user_id)
    
    if user == None:
        flash('User not found.', 'danger')
        return redirect(url_for('admin_panel'))
    
    if user.id == current_user.id:
        flash('You cannot delete your own account.', 'danger')
    else:
        username = user.username
        db.session.delete(user)
        db.session.commit()
        flash(f'User "{username}" has been permanently deleted.', 'success')
    
    return redirect(url_for('admin_panel'))


@app.route('/forgot-password', methods=['GET', 'POST'])
@limiter.limit("1000 per hour")
def forgot_password():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = ForgotPasswordForm()
    
    if form.validate_on_submit():
        email = form.email.data.lower()
        otp = form.otp.data
        
        if len(otp) == 6 and otp.isdigit():
            user = User.query.filter_by(email=email).first()
            if user:
                session['verified_user_id'] = user.id
                flash('OTP verified successfully!', 'success')
                return redirect(url_for('reset_password'))
            else:
                flash('Email not found!', 'danger')
        else:
            flash('Please enter a valid 6-digit OTP!', 'danger')
    
    return render_template('forgot_password.html', form=form)


@app.route('/reset-password', methods=['GET', 'POST'])
@limiter.limit("100 per hour")
def reset_password():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    user_id = session.get('verified_user_id')
    if user_id == None:
        flash('Please verify OTP first!', 'danger')
        return redirect(url_for('forgot_password'))
    
    user = User.query.get(user_id)
    if user == None:
        flash('Invalid session!', 'danger')
        return redirect(url_for('forgot_password'))
    
    form = ResetPasswordForm()
    
    if form.validate_on_submit():
        user.set_password(form.new_password.data)
        user.failed_login_attempts = 0
        user.account_locked_until = None
        db.session.commit()
        
        session.pop('verified_user_id', None)
        
        flash('Password reset successful! You can now login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('reset_password.html', form=form, user=user)


@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404


@app.errorhandler(429)
def ratelimit_handler(error):
    flash('Too many requests. Please try again later.', 'warning')
    return redirect(url_for('index')), 429


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500


@app.context_processor
def inject_now():
    return {'now': datetime.utcnow()}


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        create_demo_users()
        print("Database created!")
        print("=" * 50)
        print("Demo Admin Login:")
        print("  Username: admin")
        print("  Password: Admin@123")
        print("-" * 50)
        print("Demo User Login:")
        print("  Username: user")
        print("  Password: User@123")
        print("=" * 50)
    
    app.run(debug=True, port=5001)
