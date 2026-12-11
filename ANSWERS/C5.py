import pendulum
from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator
from airflow.timetables.interval import CronDataIntervalTimetable

@dag(
    dag_id='rides_incremental_load',
    schedule=CronDataIntervalTimetable('@daily', timezone='Asia/Kolkata'),
    start_date=pendulum.datetime(2026, 12, 1, tz='Asia/Kolkata'),
    end_date=pendulum.datetime(2026, 12, 4, 23, 59, tz='Asia/Kolkata'),
    catchup=True,
)
def rides_incremental_load():

    @task
    def extract(data_interval_start=None, data_interval_end=None):
        start = data_interval_start.in_timezone('Asia/Kolkata')
        end = data_interval_end.in_timezone('Asia/Kolkata')
        sql = (
            "SELECT * FROM rides "
            f"WHERE ride_date >= '{start}' "
            f"AND ride_date < '{end}'"
        )
        print(sql)
        return {"rows": 120, "day": start.to_date_string()}

    @task
    def transform(data):
        return data["rows"] - 5

    @task.bash
    def load(rows):
        return 'echo "loaded ' + str(rows) + ' rows for {{ ds }}"'

    archive = BashOperator(
        task_id='archive',
        bash_command='echo "archiving {{ ds }}"',
    )

    load(transform(extract())) >> archive

rides_incremental_load()
