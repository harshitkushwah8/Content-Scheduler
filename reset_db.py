from app import create_app
from models import db, Post, User

app = create_app()
with app.app_context():
    print("Clearing database...")
    
    # Drop all tables
    db.drop_all()
    print("✅ All tables dropped")
    
    # Recreate all tables
    db.create_all()
    print("✅ All tables recreated")
    
    # Verify
    posts = Post.query.count()
    users = User.query.count()
    print(f"Posts: {posts}, Users: {users}")
    print("✅ Database cleared and reset!")
