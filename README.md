# FastAPI Calculator with PostgreSQL and pgAdmin

This project demonstrates a FastAPI application integrated with PostgreSQL database and pgAdmin for database management. It includes SQL operations for creating tables, inserting data, querying, updating, and deleting records.

## 🚀 Project Structure

```
RawSQL/
├── app/
│   └── main.py              # FastAPI application
├── docker-compose.yml        # Docker Compose configuration
├── Dockerfile                # FastAPI app Dockerfile
├── requirements.txt          # Python dependencies
├── sql_commands.sql          # All SQL commands for the assignment
└── README.md                 # This file
```

## 📋 Prerequisites

- Docker installed on your system
- Docker Compose installed
- Basic understanding of SQL and FastAPI

## 🛠️ Setup Instructions

### Step 1: Start the Services

Run the following command to build and start all services (PostgreSQL, pgAdmin, and FastAPI):

```bash
docker-compose up --build
```

This will start:
- **PostgreSQL** on `localhost:5432`
- **pgAdmin** on `http://localhost:5050`
- **FastAPI** on `http://localhost:8000`

### Step 2: Access pgAdmin

1. Open your browser and navigate to: `http://localhost:5050`
2. Login with:
   - **Email**: `admin@admin.com`
   - **Password**: `admin`

### Step 3: Connect to PostgreSQL in pgAdmin

1. In pgAdmin, right-click on "Servers" → "Register" → "Server"
2. In the "General" tab:
   - **Name**: `PostgreSQL DB` (or any name you prefer)
3. In the "Connection" tab:
   - **Host**: `db`
   - **Port**: `5432`
   - **Maintenance database**: `fastapi_db`
   - **Username**: `postgres`
   - **Password**: `postgres`
4. Click "Save"

### Step 4: Open the Query Tool

1. In pgAdmin, expand: Servers → PostgreSQL DB → Databases → fastapi_db
2. Right-click on `fastapi_db` → "Query Tool"

## 📝 SQL Assignment Steps

All SQL commands are available in the [`sql_commands.sql`](sql_commands.sql) file. Follow these steps in the pgAdmin Query Tool:

### (A) Create Tables

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE calculations (
    id SERIAL PRIMARY KEY,
    operation VARCHAR(20) NOT NULL,
    operand_a FLOAT NOT NULL,
    operand_b FLOAT NOT NULL,
    result FLOAT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**📸 Screenshot Tip**: Capture the "Query returned successfully" message

### (B) Insert Records

```sql
INSERT INTO users (username, email) 
VALUES 
('alice', 'alice@example.com'), 
('bob', 'bob@example.com');

INSERT INTO calculations (operation, operand_a, operand_b, result, user_id)
VALUES
('add', 2, 3, 5, 1),
('divide', 10, 2, 5, 1),
('multiply', 4, 5, 20, 2);
```

**📸 Screenshot Tip**: Capture "Query returned successfully: 2 rows affected" and "3 rows affected"

### (C) Query Data

```sql
-- Retrieve all users
SELECT * FROM users;

-- Retrieve all calculations
SELECT * FROM calculations;

-- Join users and calculations
SELECT u.username, c.operation, c.operand_a, c.operand_b, c.result
FROM calculations c
JOIN users u ON c.user_id = u.id;
```

**📸 Screenshot Tip**: Capture the result tables showing the data

### (D) Update a Record

```sql
UPDATE calculations
SET result = 6
WHERE id = 1;

-- Verify the update
SELECT * FROM calculations WHERE id = 1;
```

**📸 Screenshot Tip**: Show before and after, or just the verification query result

### (E) Delete a Record

```sql
DELETE FROM calculations
WHERE id = 2;

-- Verify the deletion
SELECT * FROM calculations;
```

**📸 Screenshot Tip**: Show the remaining records after deletion

## 🌐 FastAPI Endpoints

Once the services are running, you can access:

- **API Documentation**: `http://localhost:8000/docs`
- **Health Check**: `http://localhost:8000/health`
- **Get Users**: `http://localhost:8000/users`
- **Get Calculations**: `http://localhost:8000/calculations`

### Example API Usage

```bash
# Check health
curl http://localhost:8000/health

# Get all users
curl http://localhost:8000/users

# Get all calculations with user info
curl http://localhost:8000/calculations
```

## 📊 Documentation Checklist

For your assignment submission, take screenshots of:

1. ✅ CREATE TABLE commands execution
2. ✅ INSERT statements with "rows affected" message
3. ✅ SELECT * FROM users query result
4. ✅ SELECT * FROM calculations query result
5. ✅ JOIN query showing username with calculations
6. ✅ UPDATE command execution and verification
7. ✅ DELETE command execution and verification

## 🛑 Stopping the Services

To stop all services:

```bash
docker-compose down
```

To stop and remove volumes (deletes all database data):

```bash
docker-compose down -v
```

## 🔧 Troubleshooting

### Can't connect to pgAdmin?
- Make sure port 5050 is not in use
- Wait a few seconds after running `docker-compose up` for services to fully start

### Can't connect to PostgreSQL in pgAdmin?
- Use host name `db` (not `localhost`) in pgAdmin connection settings
- Verify credentials: username `postgres`, password `postgres`

### Database connection errors in FastAPI?
- Ensure PostgreSQL container is healthy: `docker-compose ps`
- Check logs: `docker-compose logs db`

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [pgAdmin Documentation](https://www.pgadmin.org/docs/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

## 📝 Assignment Submission

1. Execute all SQL commands in pgAdmin
2. Take screenshots of each step showing:
   - The SQL command
   - The execution result
   - Any affected rows or returned data
3. Compile screenshots into a Word document or PDF
4. Add captions describing each screenshot
5. Submit according to your instructor's requirements

---

**Happy Coding! 🎉**
