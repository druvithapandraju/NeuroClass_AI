# Setup Guide

## Install

pip install -r requirements.txt

## Run Backend

uvicorn backend.main:app --reload

## Run Dashboard

streamlit run dashboard/app.py

## Run AI Engine

python ai-engine/emotion/emotion_detector.py