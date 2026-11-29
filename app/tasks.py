from datetime import datetime, timezone
from flask_mail import Message
from app import app, db, mail, celery
from app.models import Post


@celery.task(bind=True, max_retries=3, default_retry_delay=10)
def send_email_task(self, subject, sender, recipients, text_body, html_body):
    msg = Message(subject, sender=sender, recipients=recipients)
    msg.body = text_body
    msg.html = html_body
    with app.app_context():
        try:
            mail.send(msg)
        except Exception as exc:
            raise self.retry(exc=exc)


@celery.task
def publish_post(post_id):
    with app.app_context():
        post = db.session.get(Post, post_id)
        if post is not None and not post.published:
            post.published = True
            post.timestamp = datetime.now(timezone.utc)
            db.session.commit()