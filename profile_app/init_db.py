import sqlite3

# Connect to the database
conn = sqlite3.connect('profile.db')
cursor = conn.cursor()

# Create a users table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    display_name TEXT NOT NULL,
    image_filename TEXT DEFAULT 'default.png'
)
''')

# Clear existing data and insert a mock user (User ID 1) for testing
cursor.execute("DELETE FROM users")
cursor.execute("INSERT INTO users (id, display_name, image_filename) VALUES (1, 'Student User', 'default.png')")

conn.commit()
conn.close()

print("Database initialized with a mock user.")



