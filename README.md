# Ads Ranking, Search, and Recommendation Pipeline

This project implements a real-time, low-latency ad ranking and recommendation pipeline using Kafka, Flink, Redis, and ML ranking models. It supports scalable search and recommendation with feature engineering in SQL and simulated Java transformations, and is integrated with Airflow, Prometheus, and Grafana for orchestration and monitoring.

## Overview

- **Architecture**: Kafka → Flink → Redis → LightGBM/XGBoost → Airflow DAG
- **Query Latency**: <60 ms for 10,000+ daily queries
- **Feature Engineering**: SQL-based + simulated Java-style transforms
- **Monitoring**: Prometheus metrics & Grafana dashboards
- **Modeling**: LightGBM & XGBoost rankers with A/B testing support

## Directory Structure

```
ads_ranking_pipeline/
├── pipeline/
│   ├── producer.py
│   ├── consumer.py
│   ├── ranker/
│   │   ├── lightgbm_ranker.py
│   │   └── xgboost_ranker.py
│   ├── feature_engineering/
│   │   ├── sql_feature_transform.py
│   │   └── java_feature_simulation.py
│   └── search_recommendation.py
├── airflow/
│   └── dags/
│       └── pipeline_dag.py
├── config/
│   └── config.yaml
├── monitoring/
│   ├── metrics_exporter.py
│   └── prometheus.yml
├── scripts/
│   └── run_pipeline.sh
├── tests/
│   ├── test_producer.py
│   ├── test_consumer.py
│   ├── test_ranker.py
│   ├── test_features.py
│   └── test_pipeline.py
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start Kafka, Redis, and Prometheus:
```bash
./scripts/run_pipeline.sh
```

3. Access metrics at `localhost:9090`, and Grafana at `localhost:3000`.

4. Run pipeline:
```bash
python pipeline/producer.py
```

## Monitoring & A/B Testing

- Metrics exposed via `monitoring/metrics_exporter.py`
- Grafana dashboards show live pipeline status and model success rates
- A/B test configurations can be tuned inside `config/config.yaml`

## Key Technologies

- **Streaming**: Kafka, Flink
- **Ranking**: LightGBM, XGBoost
- **Data Store**: Redis
- **Orchestration**: Airflow
- **Monitoring**: Prometheus, Grafana
- **Feature Engineering**: SQL, simulated Java

## Tests

Run all tests using:

```bash
pytest tests/
```
