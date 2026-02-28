# S3 Cloud Storage Manager

A CLI-based cloud file storage manager built using AWS S3 and Boto3.

## 🚀 Features
- Upload files to S3
- Download files from S3
- List objects in bucket
- Delete objects
- Structured logging
- Docker container support

## 🏗 Architecture Overview
   - User interacts with the CLI application
   - Python application processes the request
   - Boto3 SDK sends API requests to AWS
   - IAM authenticates using configured access keys
   - Amazon S3 performs object operations (upload, download, delete, list)
   - Application logs operations locally

## 🐳 Docker Execution Flow
   - A lightweight Python base image is pulled.
   - Project dependencies (boto3) are installed.
   - Application source code is copied into the image.
   - A reusable Docker image is created.


## 🛠 Tech Stack
- Python
- Boto3 (AWS SDK for Python)
- Amazon S3
- IAM Authentication
- Docker

## 📦 Setup (Local)

1. Install AWS CLI and configure credentials:
   aws configure

2. Install dependencies:
   pip install -r requirements.txt

3. Run application:
   python3 main.py

## 🐳 Run with Docker

Build image:
docker build -t s3-cloud-storage .

Run container:
docker run -it -v ~/.aws:/root/.aws s3-cloud-storage

## 🔐 Security
Uses IAM-based authentication. AWS credentials are not stored in the repository.
