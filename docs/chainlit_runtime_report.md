# Chainlit Runtime Report

```

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Scripts\chainlit.exe\__main__.py", line 6, in <module>
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\click\core.py", line 1442, in __call__
    return self.main(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\click\core.py", line 1363, in main
    rv = self.invoke(ctx)
         ^^^^^^^^^^^^^^^^
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\click\core.py", line 1830, in invoke
    return _process_result(sub_ctx.command.invoke(sub_ctx))
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\click\core.py", line 1226, in invoke
    return ctx.invoke(self.callback, **ctx.params)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\click\core.py", line 794, in invoke
    return callback(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\chainlit\cli\__init__.py", line 217, in chainlit_run
    run_chainlit(target)
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\chainlit\cli\__init__.py", line 86, in run_chainlit
    load_module(config.run.module_name)
  File "C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\chainlit\config.py", line 619, in load_module
    spec.loader.exec_module(module)
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "D:\deep research project\deep-research-clone\app.py", line 8, in <module>
    from src.graph import run_research_with_persistence
  File "D:\deep research project\deep-research-clone\src\graph.py", line 131, in <module>
    def list_research_threads() -> List[str]:
                                   ^^^^
NameError: name 'List' is not defined. Did you mean: 'list'?

```