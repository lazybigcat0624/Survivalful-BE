import psycopg2

# Establish a connection to the PostgreSQL database
conn = psycopg2.connect(database="vegaventures999_db", user="vegaventures999_user", password="l9p2tgspzrp0", host="127.0.0.200", port="5432")
cur = conn.cursor()

# Execute a SELECT query to fetch all data from a specific table
cur.execute("SELECT * FROM users")
# cur.execute("GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO vegaventures")
data = cur.fetchall()

# Print the fetched data
for row in data:
    print(row)

# Close the cursor and the connection
cur.close()
conn.close()