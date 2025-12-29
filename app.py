import os
from flask import (
    Flask, render_template, redirect, url_for, flash,
    request, jsonify
)
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager, login_user, login_required,
    logout_user, current_user
)
from dotenv import load_dotenv
from werkzeug.utils import secure_filename

from models import db, User, Post
from forms import RegisterForm, LoginForm, PostForm
from tasks import start_scheduler

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///scheduler.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Facebook Credentials
    app.config["FACEBOOK_APP_ID"] = os.getenv("FACEBOOK_APP_ID")
    app.config["FACEBOOK_APP_SECRET"] = os.getenv("FACEBOOK_APP_SECRET")
    app.config["FACEBOOK_ACCESS_TOKEN"] = os.getenv("FACEBOOK_ACCESS_TOKEN")

    # Upload folder for images/videos
    app.config["UPLOAD_FOLDER"] = "static/uploads"
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)

    # ---------------------- LOGIN MANAGER ----------------------
    login_manager = LoginManager()
    login_manager.login_view = "login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ---------------------- INITIALIZE DB ONE TIME ----------------------
    app.init_done = False

    @app.before_request
    def startup():
        if not app.init_done:
            db.create_all()
            # start scheduler AFTER db created
            start_scheduler(app)
            app.init_done = True

    # ----------------------------- ROUTES ------------------------------

    @app.route("/")
    def index():
        return render_template("index.html")

    # ---------------------- LOGIN ----------------------
    @app.route("/login", methods=["GET", "POST"])
    def login():
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(email=form.email.data).first()
            if user and user.check_password(form.password.data):
                login_user(user)
                return redirect(url_for("dashboard"))
            flash("Invalid email or password", "danger")
        return render_template("login.html", form=form)

    # ---------------------- REGISTER ----------------------
    @app.route("/register", methods=["GET", "POST"])
    def register():
        form = RegisterForm()
        if form.validate_on_submit():
            if User.query.filter_by(email=form.email.data).first():
                flash("Email already registered", "warning")
            else:
                user = User(email=form.email.data, name=form.name.data)
                user.set_password(form.password.data)
                db.session.add(user)
                db.session.commit()
                flash("Account created. You can now login.", "success")
                return redirect(url_for("login"))
        return render_template("register.html", form=form)

    # ---------------------- DASHBOARD ----------------------
    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html")

    # ---------------------- CREATE POST ----------------------
    @app.route("/post/create", methods=["GET", "POST"])
    @login_required
    def create_post():
        form = PostForm()

        if form.validate_on_submit():

            # --------- MEDIA UPLOAD ----------
            media_file = form.media.data
            filename = None
            media_type = None

            if media_file:
                filename = secure_filename(media_file.filename)
                media_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                media_file.save(media_path)

                # detect type
                if filename.lower().endswith((".jpg", ".jpeg", ".png")):
                    media_type = "image"
                else:
                    media_type = "video"

            # --------- SAVE POST ----------
            post = Post(
                title=form.title.data,
                platform=form.platform.data,
                content=form.content.data,
                scheduled_at=form.scheduled_at.data,
                media_filename=filename,
                media_type=media_type,
                owner=current_user
            )

            db.session.add(post)
            db.session.commit()

            flash("Post scheduled successfully!", "success")
            return redirect(url_for("dashboard"))

        return render_template("create_post.html", form=form)

    # ---------------------- CALENDAR VIEW ----------------------
    @app.route("/calendar")
    @login_required
    def calendar():
        return render_template("calendar.html")

    # ---------------------- CALENDAR EVENTS API ----------------------
    @app.route("/api/events")
    @login_required
    def events():
        events = [
            {
                "title": p.title,
                "start": p.scheduled_at.isoformat(),
                "url": url_for("dashboard")
            }
            for p in current_user.posts
        ]

        return jsonify(events)

    # ---------------------- LOGOUT ----------------------
    @app.route("/logout")
    @login_required
    def logout():
        logout_user()
        return redirect(url_for("index"))

    # ---------------------- MANUAL POST NOW ----------------------
    @app.route("/post/<int:post_id>/publish", methods=["POST"])
    @login_required
    def publish_post(post_id):
        post = Post.query.get_or_404(post_id)
        if post.owner_id != current_user.id:
            flash("Unauthorized", "danger")
            return redirect(url_for("dashboard"))
        
        try:
            if post.platform.lower() == "instagram":
                from social_api import post_to_instagram
                result = post_to_instagram(post)
                post.status = "uploaded"
                flash(f"✅ Post published to Instagram!", "success")
                print(f"Instagram posting result: {result}")
            elif post.platform.lower() == "facebook":
                from social_api import post_to_facebook
                result = post_to_facebook(post)
                post.status = "uploaded"
                flash(f"✅ Post published to Facebook!", "success")
                print(f"Facebook posting result: {result}")
            else:
                post.status = "uploaded"
                flash(f"✅ Post published! (Platform: {post.platform})", "success")
            
            db.session.commit()
        except Exception as e:
            post.status = "failed"
            db.session.commit()
            flash(f"❌ Error posting: {str(e)}", "danger")
            print(f"Posting error: {str(e)}")
        
        return redirect(url_for("dashboard"))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
