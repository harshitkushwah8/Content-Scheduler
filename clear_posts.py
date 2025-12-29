from app import create_app
from models import Post, db

app = create_app()
with app.app_context():
    # Get count before
    count_before = Post.query.count()
    print(f"Posts before deletion: {count_before}")
    
    # Delete all posts
    Post.query.delete()
    db.session.commit()
    
    # Get count after
    count_after = Post.query.count()
    print(f"Posts after deletion: {count_after}")
    print("✅ All posts cleared!")
