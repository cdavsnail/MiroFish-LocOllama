import sqlite3
import time

def _get_post_info(
    cursor,
    post_id: int,
    agent_names: dict
):
    try:
        cursor.execute("""
            SELECT p.content, p.user_id, u.agent_id, u.name, u.user_name
            FROM post p
            LEFT JOIN user u ON p.user_id = u.user_id
            WHERE p.post_id = ?
        """, (post_id,))
        row = cursor.fetchone()
        if row:
            content = row[0] or ''
            user_id = row[1]
            agent_id = row[2]
            user_name_val = row[3]
            user_user_name = row[4]

            # 优先使用 agent_names 中的名称
            author_name = ''
            if agent_id is not None and agent_id in agent_names:
                author_name = agent_names[agent_id]
            elif user_id:
                author_name = user_name_val or user_user_name or ''

            return {'content': content, 'author_name': author_name}
    except Exception:
        pass
    return None

# Setup mock database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE user (
    user_id INTEGER PRIMARY KEY,
    agent_id INTEGER,
    name TEXT,
    user_name TEXT
)
""")
cursor.execute("""
CREATE TABLE post (
    post_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    content TEXT,
    quote_content TEXT,
    original_post_id INTEGER
)
""")

# Insert dummy data
agent_names = {}
for i in range(1, 1001):
    agent_id = None
    if i % 2 == 0:
        agent_id = i
        agent_names[agent_id] = f"Agent_{i}"

    cursor.execute("INSERT INTO user (user_id, agent_id, name, user_name) VALUES (?, ?, ?, ?)",
                   (i, agent_id, f"Name_{i}", f"User_Name_{i}"))

for i in range(1, 10001):
    user_id = (i % 1000) + 1
    cursor.execute("INSERT INTO post (post_id, user_id, content) VALUES (?, ?, ?)",
                   (i, user_id, f"Content for post {i}"))

conn.commit()

# Benchmark function
def run_benchmark():
    start_time = time.time()
    for i in range(1, 10001):
        _get_post_info(cursor, i, agent_names)
    end_time = time.time()
    return end_time - start_time

duration = run_benchmark()
print(f"OPTIMIZED_TIME: {duration:.4f} seconds")
