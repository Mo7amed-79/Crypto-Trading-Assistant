from apscheduler.schedulers.blocking import BlockingScheduler
from app.orchestrator import Orchestrator

sched = BlockingScheduler()

@sched.scheduled_job('interval', minutes=5)
def run_job():
    Orchestrator().run_once()


def start():
    sched.start()
