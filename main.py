import boto3
import logging
import os
from botocore.exceptions import ClientError

# ==============================
# CONFIGURATION
# ==============================
bucket_name = "your-bucket-name" # 🔥 CHANGE THIS

# Create S3 client
s3 = boto3.client('s3')

# Setup logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==============================
# FUNCTIONS
# ==============================

def upload_file():
    file_name = input("Enter file name to upload: ")

    if not os.path.exists(file_name):
        print("File does not exist.")
        logging.error(f"Upload failed - file not found: {file_name}")
        return

    try:
        s3.upload_file(file_name, bucket_name, file_name)
        print("File uploaded successfully!")
        logging.info(f"File uploaded: {file_name}")

    except ClientError as e:
        print("Upload failed.")
        logging.error(f"Upload error: {e}")


def list_files():
    try:
        response = s3.list_objects_v2(Bucket=bucket_name)

        if 'Contents' in response:
            print("\nFiles in bucket:")
            for obj in response['Contents']:
                print(f"- {obj['Key']} ({obj['Size']} bytes)")
        else:
            print("Bucket is empty.")

        logging.info("Listed bucket contents")

    except ClientError as e:
        print("Error listing files.")
        logging.error(f"List error: {e}")


def download_file():
    file_name = input("Enter file name to download: ")

    try:
        s3.download_file(bucket_name, file_name, file_name)
        print("File downloaded successfully!")
        logging.info(f"File downloaded: {file_name}")

    except ClientError as e:
        print("Download failed.")
        logging.error(f"Download error: {e}")


def delete_file():
    file_name = input("Enter file name to delete: ")

    try:
        s3.delete_object(Bucket=bucket_name, Key=file_name)
        print("File deleted successfully!")
        logging.info(f"File deleted: {file_name}")

    except ClientError as e:
        print("Delete failed.")
        logging.error(f"Delete error: {e}")


def menu():
    while True:
        print("\n--- S3 Cloud Storage ---")
        print("1. Upload File")
        print("2. List Files")
        print("3. Download File")
        print("4. Delete File")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            upload_file()
        elif choice == '2':
            list_files()
        elif choice == '3':
            download_file()
        elif choice == '4':
            delete_file()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice")


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    menu()
