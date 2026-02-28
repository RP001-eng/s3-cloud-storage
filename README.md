# S3 Cloud Storage Manager

A CLI-based cloud file storage manager built using AWS S3 and Boto3.

## 🚀 Features
- Upload files to S3
- Download files from S3
- List objects in bucket
- Delete objects
- Structured logging
- Docker container support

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



https://miro.medium.com/0%2ANTsjnil5-BOvNH9T.png<img width="1024" height="577" alt="image" src="https://github.com/user-attachments/assets/14d32d92-dd27-4421-a8f8-9c9e8f7d88d8" />
