from time import sleep
from airflow.decorators import dag, task
from pendulum import datetime, duration


@dag(
        start_date=datetime(2026,12,1),
        schedule=None,
        catchup=False
)
def celery():

        @task(queue='cpu')
        def a():
            sleep(15)
            print('task a')

        @task(queue='cpu')
        def b():
            sleep(15)
            print('task b')

        @task(queue='gpu')
        def c():
            sleep(15)
            print('task c')

        @task()
        def d():
            sleep(15)
            print('task d')

        a() >> [b(),c(),d()]

celery()
       