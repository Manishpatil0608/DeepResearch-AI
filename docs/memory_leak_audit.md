# Memory Leak Audit

**Inspection:**
- `app.py` registers listeners to the `progress_callback` singleton using `@cl.on_chat_start`.
- Code: `progress_callback.register_listener(update_ui)`

**Verification:**
- **Are callbacks unregistered?** NO. `app.py` does not contain `@cl.on_chat_end` or any call to `unregister_listener()`.
- **Duplicate listener accumulation?** YES. Every time a user refreshes the page or starts a new chat, a new listener is appended to `progress_callback._listeners`. Over time, this global array will grow indefinitely, causing severe memory leaks and broadcasting messages to stale Chainlit contexts, causing `Task was destroyed but it is pending!` errors.
