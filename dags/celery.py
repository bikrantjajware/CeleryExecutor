from airflow.decorators import dag, task
from pendulum import datetime, duration


@dag(
        start_date=datetime(2026,12,1),
        schedule=None,
        catchup=False
)
def celery():

        @task()
        def a():
            print('task a')

        @task()
        def b():
            print('task b')

        @task()
        def c():
            print('task c')

        @task()
        def d():
            print('task d')

        a() >> [b(),c(),d()]

celery()
       