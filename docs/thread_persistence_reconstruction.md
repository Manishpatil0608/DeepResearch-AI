# Thread Persistence Reconstruction

Replaced `return []` with SQLite query targeting `checkpoints` table. Extracts distinct `thread_id` records in `src/graph.py`.