import csv
import ast
import os
import psycopg
from dotenv import load_dotenv
import re

load_dotenv()

raw = []
with open("data.csv", "r") as csvFile:

    # Parse the CSV line
    csv_reader = csv.reader(csvFile)
    for row in csv_reader:
        parsed = list(row)

        # Convert string representations to actual lists
        days = ast.literal_eval(parsed[0])
        times = ast.literal_eval(parsed[1])
        room = parsed[2] if parsed[2] != "None" else "Online"
        department = parsed[3]
        course_number = parsed[4]
        course_name = parsed[5]
        instructor = parsed[6]
        section_id = parsed[7]
        raw.append([days, times, room, department, course_number, course_name, instructor, section_id])

row = raw[0] # lets try processing with the first row only
print(row)

conn_string = os.getenv("DATABASE_URL")

try:
    with psycopg.connect(conn_string) as conn:
        print("Deleting old course times...")
        with conn.cursor() as cursor:
            cursor.execute("""
                TRUNCATE TABLE course_time;           
            """)
except Exception as e:
    print(f"An error occurred while truncating course_time: {e}")

try:
    with psycopg.connect(conn_string) as conn:
        print("We connected to the database baby")
        print("-------------------------------")
        with conn.cursor() as cursor:
            for i, row in enumerate(raw):
                # Insert Room
                cursor.execute("""
                    INSERT INTO
                        room (id, wing)
                    VALUES (%s, %s)
                    ON CONFLICT (id) DO NOTHING;
                """, (row[2], re.sub(r'\d+', '', row[2])))

                # Insert Course
                cursor.execute("""
                    INSERT INTO
                        course (id, prefix, number, name)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (id) DO NOTHING;
                """, (row[7], row[3], row[4], row[5]))

                # Then finally insert course time
                # First drop rows
                

                for day in row[0]:
                    cursor.execute("""
                        INSERT INTO
                            course_time (start_time, end_time, day, room_id, course_id, instructor)
                        VALUES (%s::time, %s::time, %s, %s, %s, %s);
                    """, (row[1][0], row[1][1], day.lower(), row[2], row[7], row[6]))
                    
                    print(f"Inserting row:")
                    print(f"{day}, {row[1][0]}-{row[1][1]}, {row[2]}, {row[7]}, {row[6]}")
                    print(f"-------------------------------")
                    print(f"{i}/{len(raw)} Inserted")
                    print("\033[K\033[F", end="")
                    print("\033[K\033[F", end="")
                    print("\033[K\033[F", end="")
                    print("\033[K\033[F", end="")
                

except Exception as e:
    print(f"An error occurred: {e}")

