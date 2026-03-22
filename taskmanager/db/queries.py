USER_QUERIES = {
    "create": """
        INSERT INTO users (name, email, role)
        VALUES (%s, %s, %s)
        RETURNING id, name, email, role, created_at;
    """,
    "get_all": """
        SELECT id, name, email, role, created_at
        FROM users
        ORDER BY id;
    """,
    "get_by_id": """
        SELECT id, name, email, role, created_at
        FROM users
        WHERE id = %s;
    """,
    "update": """
        UPDATE users
        SET name = %s, email = %s, role = %s
        WHERE id = %s
        RETURNING id, name, email, role, created_at;
    """,
    "delete": """
        DELETE FROM users
        WHERE id = %s
        RETURNING id;
    """,
}


TASK_QUERIES = {
    "create": """
        INSERT INTO tasks (title, description, state, assigned_to)
        VALUES (%s, %s, %s, %s)
        RETURNING id, title, description, state, assigned_to, created_at;
    """,
    "get_all": """
        SELECT id, title, description, state, assigned_to, created_at
        FROM tasks
        ORDER BY id;
    """,
    "get_by_id": """
        SELECT id, title, description, state, assigned_to, created_at
        FROM tasks
        WHERE id = %s;
    """,
    "update": """
        UPDATE tasks
        SET title = %s, description = %s, state = %s, assigned_to = %s
        WHERE id = %s
        RETURNING id, title, description, state, assigned_to, created_at;
    """,
    "assign": """
        UPDATE tasks
        SET assigned_to = %s
        WHERE id = %s
        RETURNING id, title, description, state, assigned_to, created_at;
    """,
    "update_state": """
        UPDATE tasks
        SET state = %s
        WHERE id = %s
        RETURNING id, title, description, state, assigned_to, created_at;
    """,
    "delete": """
        DELETE FROM tasks
        WHERE id = %s
        RETURNING id;
    """,
}
