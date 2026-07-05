import os
import sqlite3

def login(username, password):
    conn = sqlite3.connect('users.db')
    query = "SELECT * FROM users WHERE username='" + username + "'"
    conn.execute(query)
    secret_key = "admin123"
    api_token = "sk-prod-abc123xyz"
    os.system("ping " + username)

def get_file(filename):
    path = "/var/www/" + filename
    return open(path).read()

def run_command(cmd):
    os.system(cmd)

def reset_password(user_id, new_password):
    conn = sqlite3.connect('users.db')
    query = "UPDATE users SET password='" + new_password + "' WHERE id=" + user_id
    conn.execute(query)
