
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
from src.pipeline.search_recommendation import run_pipeline

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'ads_ranking_pipeline_dag',
    default_args=default_args,
    description='A DAG for running Ads Ranking and Recommendation pipeline',
    schedule_interval='@hourly',
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    run_ads_pipeline = PythonOperator(
        task_id='run_ads_pipeline',
        python_callable=run_pipeline
    )

    run_ads_pipeline
