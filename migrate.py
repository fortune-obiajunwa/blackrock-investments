from database import init_db, migrate_database

if __name__ == "__main__":
    print("Preparing database...")
    init_db()
    migrate_database()
    print("Database preparation completed successfully.")
