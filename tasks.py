# tasks.py
import os
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timezone
from models import db, Post
from social_api import post_to_instagram
import traceback
import pytz

SCHED = BackgroundScheduler(timezone=os.getenv("TZ", "UTC"))

def start_scheduler(app):
    """Start the scheduler (call inside create_app once)."""
    if not SCHED.running:
        SCHED.start()
    # add the periodic job if not present
    if not any(job.id == "check_and_publish" for job in SCHED.get_jobs()):
        SCHED.add_job(check_and_publish_job, "interval", seconds=30, args=[app], id="check_and_publish", max_instances=1)

def check_and_publish_job(app):
    """Periodic job that looks for pending posts that should be published now or earlier."""
    with app.app_context():
        try:
            now = datetime.now(timezone.utc)
            # find pending Instagram posts whose scheduled_at <= now
            pending = Post.query.filter(Post.status == "pending").all()
            for p in pending:
                # scheduled_at stored as naive or tz-aware; convert to UTC naive for comparison
                sched = p.scheduled_at
                if sched.tzinfo is None:
                    # assume stored in local time; convert to UTC by localizing (simple approach: treat as UTC)
                    # Better: store timezone-aware datetimes. For now compare with naive UTC.
                    sched_utc = sched.replace(tzinfo=timezone.utc)
                else:
                    sched_utc = sched.astimezone(timezone.utc)

                if sched_utc <= now:
                    try:
                        if p.platform.lower() == "instagram":
                            res = post_to_instagram(p)
                            p.status = "uploaded"
                            p.result = str(res)
                        else:
                            # For other platforms, you can hook their functions here
                            p.status = "skipped"
                            p.result = "No auto-post handler for platform: " + p.platform
                    except Exception as e:
                        p.status = "failed"
                        p.result = f"{type(e).__name__}: {e}\n{traceback.format_exc()}"
                    db.session.commit()
        except Exception:
            # log top-level errors (if you have a logger, use it)
            print("Scheduler job error:")
            traceback.print_exc()
