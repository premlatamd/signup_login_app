from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, HiddenField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from models import User


class RegistrationForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(min=2, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(min=2, max=50)])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=8)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = HiddenField('Role', default='user')
    submit = SubmitField('Sign Up')
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already exists. Please choose another one.')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already exists. Please use another email.')
    
    def validate_password(self, password):
        pwd = password.data
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        
        for char in pwd:
            if char.isupper():
                has_upper = True
            if char.islower():
                has_lower = True
            if char.isdigit():
                has_digit = True
            if char in '!@#$%^&*(),.?":{}|<>':
                has_special = True
        
        if not has_upper:
            raise ValidationError('Password must have at least one uppercase letter')
        if not has_lower:
            raise ValidationError('Password must have at least one lowercase letter')
        if not has_digit:
            raise ValidationError('Password must have at least one number')
        if not has_special:
            raise ValidationError('Password must have at least one special character')


class LoginForm(FlaskForm):
    username = StringField('Username or Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired(), Length(min=8)])
    confirm_password = PasswordField('Confirm New Password', validators=[DataRequired(), EqualTo('new_password')])
    submit = SubmitField('Change Password')
    
    def validate_new_password(self, new_password):
        pwd = new_password.data
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        
        for char in pwd:
            if char.isupper():
                has_upper = True
            if char.islower():
                has_lower = True
            if char.isdigit():
                has_digit = True
            if char in '!@#$%^&*(),.?":{}|<>':
                has_special = True
        
        if not has_upper:
            raise ValidationError('Password must have at least one uppercase letter')
        if not has_lower:
            raise ValidationError('Password must have at least one lowercase letter')
        if not has_digit:
            raise ValidationError('Password must have at least one number')
        if not has_special:
            raise ValidationError('Password must have at least one special character')


class ForgotPasswordForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    otp = StringField('OTP Code', validators=[DataRequired(), Length(min=6, max=6)])
    submit = SubmitField('Verify OTP')


class ResetPasswordForm(FlaskForm):
    new_password = PasswordField('New Password', validators=[DataRequired(), Length(min=8)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('new_password')])
    submit = SubmitField('Reset Password')
    
    def validate_new_password(self, new_password):
        pwd = new_password.data
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        
        for char in pwd:
            if char.isupper():
                has_upper = True
            if char.islower():
                has_lower = True
            if char.isdigit():
                has_digit = True
            if char in '!@#$%^&*(),.?":{}|<>':
                has_special = True
        
        if not has_upper:
            raise ValidationError('Password must have at least one uppercase letter')
        if not has_lower:
            raise ValidationError('Password must have at least one lowercase letter')
        if not has_digit:
            raise ValidationError('Password must have at least one number')
        if not has_special:
            raise ValidationError('Password must have at least one special character')
