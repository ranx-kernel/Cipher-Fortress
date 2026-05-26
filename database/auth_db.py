import sqlite3
import bcrypt


# =====================================
# CONNECT DATABASE
# =====================================

conn = sqlite3.connect(
    "cipher_users.db"
)

cursor = conn.cursor()

# =====================================
# CREATE TABLE
# =====================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE,

    password BLOB
)
""")

conn.commit()


# =====================================
# REGISTER USER
# =====================================

def register_user(username, password):

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            """
            INSERT INTO users (
                username,
                password
            )
            VALUES (?, ?)
            """,
            (
                username,
                hashed
            )
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False


# =====================================
# LOGIN USER
# =====================================

def login_user(username, password):

    cursor.execute(
        """
        SELECT password
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    result = cursor.fetchone()

    if result:

        stored_password = result[0]

        return bcrypt.checkpw(
            password.encode(),
            stored_password
        )

    return False