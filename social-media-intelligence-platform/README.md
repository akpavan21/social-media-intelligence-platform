# Social Media Intelligence Platform

A real-time social media analytics platform that streams posts, performs sentiment analysis, detects trends, and generates business intelligence insights through an analytics dashboard.

## Problem Statement

Organizations need real-time insight from large volumes of social media content, but manual review is slow and does not scale.

## Solution

This project simulates social media ingestion through Kafka, processes streaming events with Spark, performs sentiment analysis, stores analytics-ready results, and exposes dashboard APIs through a Python FastAPI backend.

## Tech Stack

Backend: Python, FastAPI

Streaming: Kafka

Processing: Apache Spark Structured Streaming

Frontend: React, TypeScript, Vite

Database: PostgreSQL

Cloud: AWS-ready storage and deployment pattern

## Architecture

```text
Reddit / Twitter / YouTube Events
          ↓
Kafka Topic: social-posts
          ↓
Spark Structured Streaming
          ↓
Sentiment + Trend Detection
          ↓
PostgreSQL / AWS Storage Layer
          ↓
FastAPI Analytics APIs
          ↓
React Intelligence Dashboard
```

## Local Setup

### Start Kafka and PostgreSQL

```bash
docker compose up -d
```

### Run Producer

```bash
cd ingestion
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python producer.py
```

### Run Backend API

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8020
```

### Run Frontend

```bash
cd frontend
npm install
npm run dev
```

### Run Spark Job

Spark requires a local Spark installation or containerized Spark runtime.

```bash
cd streaming
spark-submit spark_sentiment_job.py
```

## Main Features

- Kafka-based social post ingestion
- Spark streaming processing flow
- Sentiment classification
- Trend and hashtag analytics
- FastAPI dashboard service
- React intelligence dashboard

## Resume Points

- Designed a real-time social media analytics platform using Kafka, Spark, AWS-ready architecture, and Python.
- Implemented sentiment analysis and trend detection pipelines for large-scale social media datasets.
- Built distributed data processing workflows and cloud-ready storage architecture for analytics workloads.
- Generated AI-driven reports and interactive dashboards to support business decision-making.

## GitHub Repository Name

`social-media-intelligence-platform`
