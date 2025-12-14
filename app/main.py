from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = FastAPI(title="FastAPI Calculator with PostgreSQL")

# Database connection parameters
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/fastapi_db")

def get_db_connection():
    """Create a database connection"""
    conn = psycopg2.connect(DATABASE_URL)
    return conn

class CalculationRequest(BaseModel):
    operation: str
    operand_a: float
    operand_b: float
    user_id: int

class UserCreate(BaseModel):
    username: str
    email: str

@app.get("/")
def read_root():
    return {
        "message": "Welcome to FastAPI Calculator with PostgreSQL!",
        "endpoints": {
            "users": "/users",
            "calculations": "/calculations",
            "docs": "/docs"
        }
    }

@app.get("/health")
def health_check():
    """Check database connection"""
    try:
        conn = get_db_connection()
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.post("/users")
def create_user(user: UserCreate):
    """Create a new user"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            "INSERT INTO users (username, email) VALUES (%s, %s) RETURNING *",
            (user.username, user.email)
        )
        new_user = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return {"message": "User created successfully", "user": new_user}
    except Exception as e:
        return {"error": str(e)}

@app.get("/users")
def get_users():
    """Get all users"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM users")
        users = cur.fetchall()
        cur.close()
        conn.close()
        return {"users": users}
    except Exception as e:
        return {"error": str(e)}

@app.post("/calculate")
def calculate(calc: CalculationRequest):
    """Perform calculation and store in database"""
    try:
        # Perform calculation
        operations = {
            "add": lambda a, b: a + b,
            "subtract": lambda a, b: a - b,
            "multiply": lambda a, b: a * b,
            "divide": lambda a, b: a / b if b != 0 else None
        }
        
        if calc.operation not in operations:
            return {"error": "Invalid operation. Use: add, subtract, multiply, divide"}
        
        result = operations[calc.operation](calc.operand_a, calc.operand_b)
        
        if result is None:
            return {"error": "Division by zero"}
        
        # Store in database
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            """INSERT INTO calculations (operation, operand_a, operand_b, result, user_id)
               VALUES (%s, %s, %s, %s, %s) RETURNING *""",
            (calc.operation, calc.operand_a, calc.operand_b, result, calc.user_id)
        )
        calculation = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        return {"message": "Calculation stored successfully", "calculation": calculation}
    except Exception as e:
        return {"error": str(e)}

@app.get("/calculations")
def get_calculations():
    """Get all calculations with user information"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            SELECT u.username, c.id, c.operation, c.operand_a, c.operand_b, c.result, c.timestamp
            FROM calculations c
            JOIN users u ON c.user_id = u.id
            ORDER BY c.timestamp DESC
        """)
        calculations = cur.fetchall()
        cur.close()
        conn.close()
        return {"calculations": calculations}
    except Exception as e:
        return {"error": str(e)}
