# Gemini Validation Results

## STEP 1
STDOUT: LLM= gemini
SEARCH= tavily
STDERR: 

## STEP 2
STDOUT: ChatGoogleGenerativeAI
STDERR: 

## STEP 3
Query: Agentic AI Frameworks 2026
Results Count: 5
URLs: ['https://www.instaclustr.com/education/agentic-ai/agentic-ai-frameworks-top-10-options-in-2026', 'https://akka.io/blog/agentic-ai-frameworks', 'https://blog.jetbrains.com/pycharm/2026/06/top-agentic-frameworks-for-building-applications-2026', 'https://rhesis.ai/post/picking-agentic-framework-2026', 'https://www.linkedin.com/pulse/ai-agent-frameworks-2026-how-choose-build-scale-agentic-systems-ew8qf']
API Errors: None
Provider Used: TavilyProvider


## STEP 4
STDOUT:
```

```
STDERR:
```
INFO:__main__:Starting research on: What is Agentic AI?
INFO:__main__:Using Provider: gemini
INFO:google_genai.models:AFC is enabled with max remote calls: 10.
ERROR:src.agents:Planning attempt 1 failed: Error calling model 'gemini-1.5-pro' (NOT_FOUND): 404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-1.5-pro is not found for API version v1beta, or is not supported for generateContent. Call ModelService.ListModels to see the list of available models and their supported methods.', 'status': 'NOT_FOUND'}}
INFO:google_genai.models:AFC is enabled with max remote calls: 10.
ERROR:src.agents:Planning attempt 2 failed: Error calling model 'gemini-1.5-pro' (NOT_FOUND): 404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-1.5-pro is not found for API version v1beta, or is not supported for generateContent. Call ModelService.ListModels to see the list of available models and their supported methods.', 'status': 'NOT_FOUND'}}
INFO:google_genai.models:AFC is enabled with max remote calls: 10.
ERROR:src.agents:Planning attempt 3 failed: Error calling model 'gemini-1.5-pro' (NOT_FOUND): 404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-1.5-pro is not found for API version v1beta, or is not supported for generateContent. Call ModelService.ListModels to see the list of available models and their supported methods.', 'status': 'NOT_FOUND'}}
ERROR:src.graph:Planning failed: Planning failed: Error calling model 'gemini-1.5-pro' (NOT_FOUND): 404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-1.5-pro is not found for API version v1beta, or is not supported for generateContent. Call ModelService.ListModels to see the list of available models and their supported methods.', 'status': 'NOT_FOUND'}}
ERROR:__main__:Research failed: Planning failed: Error calling model 'gemini-1.5-pro' (NOT_FOUND): 404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-1.5-pro is not found for API version v1beta, or is not supported for generateContent. Call ModelService.ListModels to see the list of available models and their supported methods.', 'status': 'NOT_FOUND'}}
ERROR:asyncio:Task was destroyed but it is pending!
task: <Task pending name='Task-47' coro=<BaseApiClient.aclose() running at C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\google\genai\_api_client.py:2174>>
C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\asyncio\base_events.py:712: RuntimeWarning: coroutine 'BaseApiClient.aclose' was never awaited
  self._ready.clear()
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
ERROR:asyncio:Task was destroyed but it is pending!
task: <Task pending name='Task-48' coro=<BaseApiClient.aclose() running at C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\google\genai\_api_client.py:2174>>
ERROR:asyncio:Task was destroyed but it is pending!
task: <Task pending name='Task-49' coro=<BaseApiClient.aclose() running at C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\google\genai\_api_client.py:2174>>
```
Report Length: 0

## STEP 5
Started: False
Port: 
URL: 
Logs:
2026-06-19 03:19:41 - ERROR - src.utils.history - Failed to load history: Expecting value: line 3 column 14 (char 19)

