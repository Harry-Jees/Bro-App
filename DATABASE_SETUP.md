# BroApp Database Setup

## Database Server Configuration

**Server Type:** MySQL 8.0+  
**Host:** `localhost`  
**Port:** optional; defaults to `3306` if omitted

## Database & Credentials

**Database Name:** `bro_app`

Store your MySQL login in `credentials.txt` or via `BROAPP_*` environment variables:

Application SQL is centralized in `db_helper.py`; all data values use MySQL `%s`
placeholders, and writes commit explicitly or roll back on failure.

After setup, seed linked demo data with:

```text
python -m database.seed_sample_data
```

```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "student"
DB_NAME = "bro_app"
```

## Database Tables (11 Total)

1. **users** - User accounts (buddy, bro, dude roles)
2. **buddy_details** - Buddy-specific profile data
3. **bro_details** - Bro-specific profile data with skills & rating
4. **dude_details** - Dude-specific profile data
5. **tasks** - Task listings and assignments
6. **chat_messages** - Chat conversations between users
7. **reviews** - Task completion reviews and ratings
8. **notifications** - User notifications
9. **driver_requests** - Driver request records
10. **friends** - Friend connections between users
11. **pooling** - Ride pooling information

## Application Configuration

`database/db_config.py` reads values from `credentials.txt` first, then from `BROAPP_DB_*` environment variables.
If you want the project to use a different server, update those values and rerun the bootstrap script below.

## Bootstrap Script

Run the schema loader after the credentials are in place:

```bash
python -m database.setup_database --verify
```

That script:
- creates the `bro_app` database if needed,
- runs `database/schema.sql`,
- verifies that all 11 tables exist.

## Testing the Connection

```bash
python -c "from database.db_connection import get_connection; conn = get_connection(); print('OK' if conn else 'FAIL'); conn and conn.close()"
```

## Next Steps

- Add your MySQL username and password to `credentials.txt`
- Run `python -m database.setup_database --verify`
- Start the app with `python main.py`
