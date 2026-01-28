from datetime import timedelta
from airflow.models import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from pathlib import Path
import pandas as pd

# File paths
input_file = Path('/etc/passwd')
extracted_file = Path('extracted-data.txt')
transformed_file = Path('transformed.txt')
output_file = Path('data_for_analytics.csv')

def extract(input_file, extracted_file):
    print("Inside Extract")
    with input_file.open('r') as infile, extracted_file.open('w') as outfile:
        for line in infile:
            fields = line.split(':')
            if len(fields) >= 6:
                outfile.write(f"{fields[0]}:{fields[2]}:{fields[5]}\n")

def transform(extracted_file, transformed_file):
    print("Inside Transform")
    with extracted_file.open('r') as infile, transformed_file.open('w') as outfile:
        for line in infile:
            processed_line = line.replace(':', ',')
            outfile.write(processed_line)

def load(transformed_file, output_file):
    print("Inside Load")
    with transformed_file.open('r') as infile, output_file.open('w') as outfile:
        for line in infile:
            outfile.write(line)

def check(output_file):
    print("Inside Check")
    df = pd.read_csv(output_file)
    print(df.head())

default_args = {
    'owner': 'Your name',
    'start_date': days_ago(0),
    'email': ['your email'],
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'my-first-python-etl-dag',
    default_args=default_args,
    description='My first DAG',
    schedule_interval=timedelta(days=1),
)

execute_extract = PythonOperator(
    task_id='extract',
    python_callable=extract,
    op_args=[input_file, extracted_file],
    dag=dag,
)

execute_transform = PythonOperator(
    task_id='transform',
    python_callable=transform,
    op_args=[extracted_file, transformed_file],
    dag=dag,
)

execute_load = PythonOperator(
    task_id='load',
    python_callable=load,
    op_args=[transformed_file, output_file],
    dag=dag,
)

execute_check = PythonOperator(
    task_id='check',
    python_callable=check,
    op_args=[output_file],
    dag=dag,
)

execute_extract >> execute_transform >> execute_load >> execute_check
