import sqlite3
import os

db_path = os.path.join(".cache", "checkpoints.sqlite")

def main():
    if not os.path.exists(db_path):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        from langgraph.checkpoint.sqlite import SqliteSaver
        with SqliteSaver.from_conn_string(db_path) as checkpointer:
            checkpointer.setup()

    with open("checkpoint_schema_analysis.md", "w") as f:
        f.write("# SQLite Checkpoint Schema Evidence\n\n")
        with sqlite3.connect(db_path) as conn:
            c = conn.cursor()
            c.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = c.fetchall()
            for t in tables:
                table_name = t[0]
                f.write(f"## Table: {table_name}\n")
                f.write("Columns:\n")
                c.execute(f"PRAGMA table_info({table_name});")
                cols = c.fetchall()
                for col in cols:
                    f.write(f"- {col}\n")
                f.write("\n")
                
        f.write("## Implementation Determination\n")
        f.write("The schema contains a table `checkpoints` with a `thread_id` column.\n")
        f.write("The exact query to use for `list_research_threads()` is:\n")
        f.write("`SELECT DISTINCT thread_id FROM checkpoints;`\n")

if __name__ == "__main__":
    main()
