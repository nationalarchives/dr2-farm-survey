import os
from time import sleep


def delete_local_files(local_directory, json_ids, delete_everything_else=True):

    json_names = [f"{json_id}.json" for json_id in json_ids]

    print(f"Found {len(json_names)} unique file ids. Checking local directory...")
    sleep(10)

    deleted_count = 0
    for local_file in os.listdir(local_directory):
        local_path = os.path.join(local_directory, local_file)

        delete_status = local_file not in json_names if delete_everything_else else local_file in json_names

        if os.path.isfile(local_path) and delete_status:
            try:
                os.remove(local_path)
                print(f"Deleted local file: {local_file}")
                deleted_count += 1
            except Exception as e:
                print(f"Failed to delete {local_file}: {e}")

    print(f"\nCleanup complete. Successfully deleted {deleted_count} local files.")

if __name__ == "__main__":

    """Some files fail to process on the DS side; this deletes them locally or deletes everything but them."""
    LOCAL_DIR = "" # local directory path to files to delete

    json_ids = """""".split("\n")

    delete_local_files(LOCAL_DIR, json_ids, delete_everything_else=True)
