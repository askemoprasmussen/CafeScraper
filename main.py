
from dotenv.main import logger
from database import create_DB, populate_DB, export_csv
from google_places import search_nearby


def main():
    print("Initiating database...")
    create_DB()
    print("Initiating Nearby Search...")
    result = search_nearby()
    print("Populating database...")
    populate_DB(result)
    export_csv()


if __name__=="__main__":
    main()