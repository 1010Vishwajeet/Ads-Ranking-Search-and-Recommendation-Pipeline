#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Start Kafka and Redis
echo "Starting Kafka and Redis..."
docker-compose up -d kafka redis

# Run Kafka producer
echo "Running Kafka producer..."
python kafka/producer.py &

# Run Kafka consumer
echo "Running Kafka consumer..."
python kafka/consumer.py &

# Start Prometheus and Grafana monitoring
echo "Starting Prometheus and Grafana..."
docker-compose up -d prometheus grafana

# Trigger Airflow DAG
echo "Triggering Airflow DAG..."
airflow dags trigger pipeline_dag

echo "Pipeline started successfully."
