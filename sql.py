import sqlite3

# Connect to SQLite database (It will create the file if it doesn't exist)
connection = sqlite3.connect("student.db")

# Create a cursor object to execute SQL commands
cursor = connection.cursor()

# Create the STUDENT table structure
table_info = """
CREATE TABLE IF NOT EXISTS STUDENT(
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
);
"""
cursor.execute(table_info)

# Insert some mock records to query against
students_data = [
    ('Akash', 'Data Science', 'A', 95),
    ('John', 'Data Science', 'B', 88),
    ('Ananya', 'Web Development', 'A', 78),
    ('Vikram', 'DevOps', 'B', 91),
    ('Sarah', 'Data Science', 'A', 92),
    ('Rahul', 'Web Development', 'B', 85)
]

cursor.executemany("INSERT INTO STUDENT VALUES (?, ?, ?, ?)", students_data)

# Verify the data was inserted properly by printing it to terminal
print("The inserted records are:")
data = cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)

# Commit your changes and close the file stream safely
connection.commit()
connection.close()
print("Successfully created student.db with mock student data!")
