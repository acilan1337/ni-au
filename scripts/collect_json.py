import json
import sys
from pathlib import Path
from extract_results import extract_results

db_path = Path("~/projects/ni-au/data/database.json").expanduser()

def copy_json_to_database(one_json):
    with open(db_path, "r") as f:
        db_data = json.load(f)

        db_data[one_json.get("calc_id")] = one_json

        with open(db_path, "w") as f:
            json.dump(db_data, f, indent=4)


def collect_jsons(folder_path):
    folder = Path(folder_path).resolve()

    for item in folder.iterdir():
        if item.is_dir():
            collect_jsons(item)
        elif item.suffix == ".json" and item.name != "database.json":
            with open(item, "r") as f:
                one_json = json.load(f)
                if one_json.get('calc_id') is not None:
                    copy_json_to_database(one_json)
                    print(f"+ Added: {one_json.get('calc_id')}")


if __name__ =="__main__":

    folder_path = sys.argv[1] if len(sys.argv) > 1 else "."
    collect_jsons(folder_path)
