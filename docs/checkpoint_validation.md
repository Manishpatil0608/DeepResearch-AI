# Checkpoint Database Validation

- **File creation:** Successfully creates `.cache/checkpoints.sqlite` using `os.makedirs`.
- **Schema creation:** Handled dynamically by `SqliteSaver.from_conn_string().setup()`.
- **Thread persistence:** `list_research_threads()` correctly pulls `thread_id` from the schema.
- **Resume compatibility:** The graph supports passing `config={"configurable": {"thread_id": ...}}` to resume state.
