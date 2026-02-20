# Errors & Lessons Learned

This is a persistent memory file. The AI **must** read this before every task and **must** append to it whenever a mistake is made or a lesson is learned.

## Rules for the AI

1. **Read this file** at the start of every task.
2. **Never repeat** any mistake documented below.
3. **Automatically append** a new entry whenever you:
   - Make an error the user has to correct
   - Discover something that doesn't work as expected
   - Get corrected by the user on an approach or assumption
4. Use the exact format shown below when adding entries.

---

## Error Log

<!-- APPEND NEW ENTRIES BELOW THIS LINE — newest at the bottom -->

### 2026-02-12 — Wrong setuptools build-backend path
- **What went wrong**: Used `setuptools.backends._legacy:_Backend` as the `build-backend` in `pyproject.toml`
- **Why**: That module doesn't exist. It caused `BackendUnavailable: Cannot import 'setuptools.backends._legacy'`
- **Lesson**: The correct setuptools build backend is `setuptools.build_meta`

### 2026-02-12 — Wrong pydantic-ai 0.8.x API (result_type / result.data)
- **What went wrong**: Used `result_type=` and `result.data` which are from older pydantic-ai versions
- **Why**: pydantic-ai 0.8.x renamed these — caused `Unknown keyword arguments: result_type`
- **Lesson**: In pydantic-ai >=0.8, use `output_type=` (not `result_type`) and `result.output` (not `result.data`)
