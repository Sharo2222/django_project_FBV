from sqlite3 import connect

import MySQLdb
from django.core.management import BaseCommand
from config.settings import USER, PASSWORD, HOST, PORT, PAD_DATABASE, DATABASE

class Command(BaseCommand):
    def handle(self, *args, **options):
        try:
            conn = MySQLdb.connect(
                host=HOST,
                user=USER,
                passwd=PASSWORD,
                db=PAD_DATABASE,
                autocommit=True
            )
            cursor = conn.cursor()
            cursor.execute(fr"CREATE DATABASE {DATABASE};")
        except Exception as e:
            print(e)
        else:
            print("Database created")


