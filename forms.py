from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, DateTimeField
from wtforms.validators import DataRequired, Email, Length

class RegisterForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    name = StringField("Name")
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Register")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")

from flask_wtf.file import FileField, FileAllowed

class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    platform = SelectField(
        "Platform",
        choices=[("instagram", "Instagram"), ("youtube", "YouTube"),
                 ("linkedin", "LinkedIn"), ("blog", "Blog")],
        validators=[DataRequired()]
    )
    content = TextAreaField("Content")
    media = FileField("Upload Image/Video", validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'mp4', 'mov', 'avi'], "Media files only!")
    ])
    scheduled_at = DateTimeField(
        "Schedule Date & Time (YYYY-MM-DD HH:MM)",
        format="%Y-%m-%d %H:%M",
        validators=[DataRequired()]
    )
    submit = SubmitField("Schedule Post")


