from app import create_app
from models import Post, db

app = create_app()
ctx = app.app_context()
ctx.push()

# Check what posts exist
posts = Post.query.all()
print(f"Total posts in database: {len(posts)}")
for p in posts:
    print(f"  ID: {p.id}, Title: {p.title}, Status: {p.status}")

# Delete all posts
Post.query.delete()
db.session.commit()

# Verify deletion
count = Post.query.count()
print(f"\nAfter deletion: {count} posts")
print("✅ All posts deleted from database!")
