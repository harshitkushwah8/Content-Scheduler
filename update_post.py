from models import db, Post
from app import create_app

app = create_app()
app.app_context().push()

post = Post.query.filter_by(title='coffee day').first()
if post:
    post.media_filename = 'coffee.jpg'
    post.media_type = 'image'
    post.status = 'uploaded'
    db.session.commit()
    print(f'✓ Updated: {post.title} | Status: {post.status} | Image: {post.media_filename}')
else:
    print('Post not found')
