import os
from time import sleep

import boto3

def delete_local_files_if_in_s3(bucket_name, env, fs_directory, county_prefix):
    local_directory = f"{fs_directory}/{county_prefix}"
    s3_prefix = f"jsons-to-process/{env}/{county_prefix}"
    s3_client = boto3.client("s3")
    paginator = s3_client.get_paginator("list_objects_v2")

    print(f"Fetching file names from s3://{bucket_name}/{s3_prefix}...")

    s3_filenames = set()

    try:
        for page in paginator.paginate(Bucket=bucket_name, Prefix=s3_prefix):
            if "Contents" in page:
                for obj in page["Contents"]:
                    s3_key = obj["Key"]

                    # Skip the prefix directory "/"
                    if s3_key.endswith("/"):
                        continue

                    filename = os.path.basename(s3_key)
                    if filename:
                        s3_filenames.add(filename)

    except Exception as e:
        print(f"Error connecting to S3 or listing objects: {e}")
        return

    if not s3_filenames:
        print(f"No files found at {s3_prefix}.")
        return

    print(f"Found {len(s3_filenames)} unique files at {s3_prefix}. Checking local directory...\n")
    sleep(10)

    deleted_count = 0
    for local_file in os.listdir(local_directory):
        local_path = os.path.join(local_directory, local_file)

        if os.path.isfile(local_path) and local_file in s3_filenames:
            try:
                os.remove(local_path)
                print(f"Deleted local file: {local_file}")
                deleted_count += 1
            except Exception as e:
                print(f"Failed to delete {local_file}: {e}")

    print(f"\nCleanup complete. Successfully deleted {deleted_count} local files.")

if __name__ == "__main__":
    """Sometimes the files fail to upload to S3; this finds the ones that have been uploaded and deletes them locally
    so that the remaining ones could be uploaded (without duplication)"""
    LOCAL_DIR = "" # Path to your local directory with files in
    BUCKET = "dr2-farm-survey"

    env = "" # staging or live
    county_prefix = ""  # Make sure to include the trailing slash e.g. DH/MAF32/V1/

    delete_local_files_if_in_s3(BUCKET, env, LOCAL_DIR, county_prefix)
