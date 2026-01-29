import MySQLdb
import os
from dotenv import load_dotenv

load_dotenv()

def init_db():
    host = os.getenv('MYSQL_HOST', 'localhost')
    user = os.getenv('MYSQL_USER', 'root')
    password = os.getenv('MYSQL_PASSWORD', '')
    db_name = os.getenv('MYSQL_DB', 'jumbo_bakery')

    print(f"Attempting to connect to MySQL at {host} as {user}...")

    try:
        # Connect without DB first to create it
        conn = MySQLdb.connect(host=host, user=user, passwd=password)
        cursor = conn.cursor()
        
        # Create DB
        print(f"Creating database '{db_name}' if not exists...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        conn.commit()
        cursor.close()
        conn.close()

        # Connect to the specific DB
        print(f"Connecting to database '{db_name}'...")
        conn = MySQLdb.connect(host=host, user=user, passwd=password, db=db_name)
        cursor = conn.cursor()

        # Read schema.sql
        print("Executing schema.sql...")
        with open('schema.sql', 'r') as f:
            schema = f.read()
            
        # Execute schema commands (handling multiple statements)
        # MySQLdb might not support executing multiple statements in one execute() call comfortably depending on version.
        # Let's split by semicolon or use specific approach.
        # Easier approach: Use cursor.nextset() if multiple results, but execute() usually takes one statement.
        # We'll split manually or use a loop.
        
        statements = schema.split(';')
        for statement in statements:
            if statement.strip():
                cursor.execute(statement)
        
        conn.commit()
        print("Database initialized successfully!")
        
        cursor.close()
        conn.close()

    except MySQLdb.OperationalError as e:
        if e.args[0] == 1045:
            print(f"\n[ERROR] Access Denied! Please check your password in .env file.")
            print(f"Current configuration: User={user}, Password={'*' * len(password) if password else '(empty)'}")
        else:
            print(f"\n[ERROR] Operational Error: {e}")
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")

if __name__ == "__main__":
    init_db()
