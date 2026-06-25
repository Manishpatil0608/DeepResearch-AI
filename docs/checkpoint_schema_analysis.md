# SQLite Checkpoint Schema Evidence

## Table: checkpoints
Columns:
- (0, 'thread_id', 'TEXT', 1, None, 1)
- (1, 'checkpoint_ns', 'TEXT', 1, "''", 2)
- (2, 'checkpoint_id', 'TEXT', 1, None, 3)
- (3, 'parent_checkpoint_id', 'TEXT', 0, None, 0)
- (4, 'type', 'TEXT', 0, None, 0)
- (5, 'checkpoint', 'BLOB', 0, None, 0)
- (6, 'metadata', 'BLOB', 0, None, 0)

## Table: writes
Columns:
- (0, 'thread_id', 'TEXT', 1, None, 1)
- (1, 'checkpoint_ns', 'TEXT', 1, "''", 2)
- (2, 'checkpoint_id', 'TEXT', 1, None, 3)
- (3, 'task_id', 'TEXT', 1, None, 4)
- (4, 'idx', 'INTEGER', 1, None, 5)
- (5, 'channel', 'TEXT', 1, None, 0)
- (6, 'type', 'TEXT', 0, None, 0)
- (7, 'value', 'BLOB', 0, None, 0)

## Implementation Determination
The schema contains a table `checkpoints` with a `thread_id` column.
The exact query to use for `list_research_threads()` is:
`SELECT DISTINCT thread_id FROM checkpoints;`
