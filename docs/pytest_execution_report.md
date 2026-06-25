# Pytest Execution Report

```
============================= test session starts =============================
platform win32 -- Python 3.12.3, pytest-8.4.1, pluggy-1.6.0 -- C:\Users\manis\AppData\Local\Programs\Python\Python312\python.exe
cachedir: .pytest_cache
rootdir: D:\deep research project\deep-research-clone
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.0, langsmith-0.8.16, asyncio-1.4.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 40 items

tests/test_agents.py::test_planner PASSED                                [  2%]
tests/test_agents.py::test_searcher FAILED                               [  5%]
tests/test_agents.py::test_synthesizer FAILED                            [  7%]
tests/test_agents.py::test_writer PASSED                                 [ 10%]
tests/test_app.py::test_start FAILED                                     [ 12%]
tests/test_app.py::test_start_research FAILED                            [ 15%]
tests/test_app.py::test_start_research_error FAILED                      [ 17%]
tests/test_cache.py::test_cache_set_get PASSED                           [ 20%]
tests/test_callbacks.py::test_progress_callback PASSED                   [ 22%]
tests/test_citations.py::test_citation_formatting PASSED                 [ 25%]
tests/test_citations.py::test_references_section PASSED                  [ 27%]
tests/test_citations.py::test_update_report_citations PASSED             [ 30%]
tests/test_config.py::test_default_config FAILED                         [ 32%]
tests/test_config.py::test_tavily_validation FAILED                      [ 35%]
tests/test_config.py::test_llm_provider_validation FAILED                [ 37%]
tests/test_credibility.py::test_score_url PASSED                         [ 40%]
tests/test_execution_layer.py::test_ddg_provider_real_search FAILED      [ 42%]
tests/test_execution_layer.py::test_insight_extraction PASSED            [ 45%]
tests/test_execution_layer.py::test_thread_persistence_query PASSED      [ 47%]
tests/test_exports.py::test_export_formats PASSED                        [ 50%]
tests/test_graph.py::test_routing_logic PASSED                           [ 52%]
tests/test_history.py::test_history_tracking PASSED                      [ 55%]
tests/test_llm_tracker.py::test_estimate_tokens PASSED                   [ 57%]
tests/test_llm_tracker.py::test_tracker_logic PASSED                     [ 60%]
tests/test_llm_tracker.py::test_decorator PASSED                         [ 62%]
tests/test_main.py::test_main_async_success PASSED                       [ 65%]
tests/test_main.py::test_main_async_error PASSED                         [ 67%]
tests/test_prompts.py::test_planner_prompts PASSED                       [ 70%]
tests/test_prompts.py::test_searcher_prompts PASSED                      [ 72%]
tests/test_prompts.py::test_synthesizer_prompts PASSED                   [ 75%]
tests/test_prompts.py::test_writer_prompts PASSED                        [ 77%]
tests/test_state.py::test_search_query_initialization PASSED             [ 80%]
tests/test_state.py::test_search_result_initialization PASSED            [ 82%]
tests/test_state.py::test_report_section_initialization PASSED           [ 85%]
tests/test_state.py::test_research_plan_initialization PASSED            [ 87%]
tests/test_state.py::test_research_state_initialization PASSED           [ 90%]
tests/test_web_utils.py::test_circuit_breaker_flow PASSED                [ 92%]
tests/test_web_utils.py::test_is_valid_url PASSED                        [ 95%]
tests/test_web_utils.py::test_web_search_tool_fallback PASSED            [ 97%]
tests/test_web_utils.py::test_content_extractor_parse PASSED             [100%]

================================== FAILURES ===================================
________________________________ test_searcher ________________________________

mock_create_agent = <MagicMock name='create_react_agent' id='2326545263376'>

    @pytest.mark.asyncio
    @patch("src.agents.create_react_agent")
    async def test_searcher(mock_create_agent):
        searcher = ResearchSearcher()
    
        mock_agent = AsyncMock()
        mock_agent.ainvoke.return_value = {"messages": []}
        mock_create_agent.return_value = mock_agent
    
        plan = ResearchPlan(
            topic="t", objectives=[], search_queries=[SearchQuery(query="q", purpose="p")], report_outline=[]
        )
        state = ResearchState(research_topic="test topic", plan=plan)
    
        res = await searcher.search(state)
        assert "search_results" in res
>       assert len(res["search_results"]) == 1
E       assert 0 == 1
E        +  where 0 = len([])

tests\test_agents.py:43: AssertionError
______________________________ test_synthesizer _______________________________

mock_prompt = <MagicMock name='ChatPromptTemplate' id='2326562379904'>

    @pytest.mark.asyncio
    @patch("src.agents.ChatPromptTemplate")
    async def test_synthesizer(mock_prompt):
        synthesizer = ResearchSynthesizer()
        mock_chain = AsyncMock()
        mock_chain.ainvoke.return_value = ["finding 1"]
        mock_prompt.from_messages.return_value.__or__.return_value.__or__.return_value = mock_chain
    
        state = ResearchState(research_topic="test", search_results=[SearchResult(query="q", title="t", url="u", snippet="s")])
>       res = await synthesizer.synthesize(state)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_agents.py:54: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\llm_tracker.py:79: in async_wrapper
    result = await func(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.agents.ResearchSynthesizer object at 0x0000021DB1EC9850>
state = ResearchState(research_topic='test', plan=None, search_results=[SearchResult(query='q', title='t', url='u', snippet='s...ality_score=None, credibility_scores=[], llm_calls=0, total_input_tokens=0, total_output_tokens=0, llm_call_details=[])

    @track_llm_call("synthesizer", "synthesize")
    async def synthesize(self, state: ResearchState) -> Dict[str, Any]:
        progress_callback.emit_synthesis_start()
    
        results_str = ""
        for r in state.search_results:
>           score = state.credibility_scores.get(r.url, {}).get("score", 0)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AttributeError: 'list' object has no attribute 'get'

src\agents.py:144: AttributeError
_________________________________ test_start __________________________________

mock_msg = <MagicMock name='Message' id='2326562537104'>

    @patch("chainlit.Message")
    @pytest.mark.asyncio
    async def test_start(mock_msg):
        from app import start
>       await start()

tests\test_app.py:9: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    @cl.on_chat_start
    async def start():
        """Initializes the UI on application start."""
>       await cl.Message(content="Welcome to the **Deep Research Agent**. What topic would you like to research?").send()
E       TypeError: object MagicMock can't be used in 'await' expression

app.py:58: TypeError
_____________________________ test_start_research _____________________________

mock_msg = <MagicMock name='Message' id='2326563637872'>
mock_run = <AsyncMock name='run_research_with_updates' id='2326563641664'>

    @patch("app.run_research_with_updates", new_callable=AsyncMock)
    @patch("chainlit.Message")
    @pytest.mark.asyncio
    async def test_start_research(mock_msg, mock_run):
        from app import start_research
    
        class DummyState:
            def __init__(self):
                self.error = None
                self.final_report = "Test report"
            def dict(self):
                return {"final_report": self.final_report}
    
        mock_run.return_value = DummyState()
    
        msg = cl.Message(content="Quantum Computing")
>       await start_research(msg)

tests\test_app.py:28: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

message = <MagicMock name='Message()' id='2326563646032'>

    @cl.on_message
    async def start_research(message: cl.Message):
        """Main entrypoint triggered by user chat input."""
        topic = message.content
        thread_id = str(int(time.time()))
    
        # Track execution
        history_mgr.add_research(topic)
    
>       await cl.Message(content=f"Initializing research sequence for: **{topic}**").send()
E       TypeError: object MagicMock can't be used in 'await' expression

app.py:140: TypeError
------------------------------ Captured log call ------------------------------
ERROR    src.utils.history:history.py:32 Failed to save history: Object of type MagicMock is not JSON serializable
__________________________ test_start_research_error __________________________

mock_msg = <MagicMock name='Message' id='2326563832272'>
mock_run = <AsyncMock name='run_research_with_updates' id='2326563836016'>

    @patch("app.run_research_with_updates", new_callable=AsyncMock)
    @patch("chainlit.Message")
    @pytest.mark.asyncio
    async def test_start_research_error(mock_msg, mock_run):
        from app import start_research
    
        class DummyStateError:
            def __init__(self):
                self.error = "Mocked failure"
    
        mock_run.return_value = DummyStateError()
    
        msg = cl.Message(content="Fail Topic")
>       await start_research(msg)

tests\test_app.py:46: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

message = <MagicMock name='Message()' id='2326563840240'>

    @cl.on_message
    async def start_research(message: cl.Message):
        """Main entrypoint triggered by user chat input."""
        topic = message.content
        thread_id = str(int(time.time()))
    
        # Track execution
        history_mgr.add_research(topic)
    
>       await cl.Message(content=f"Initializing research sequence for: **{topic}**").send()
E       TypeError: object MagicMock can't be used in 'await' expression

app.py:140: TypeError
------------------------------ Captured log call ------------------------------
ERROR    src.utils.history:history.py:32 Failed to save history: Object of type MagicMock is not JSON serializable
_____________________________ test_default_config _____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000021DB1FFE600>

    def test_default_config(monkeypatch):
        # Ensure a clean environment
        monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    
        config = ResearchConfig()
>       assert config.llm_provider == "openai"
E       AssertionError: assert 'gemini' == 'openai'
E         
E         - openai
E         + gemini

tests\test_config.py:11: AssertionError
___________________________ test_tavily_validation ____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000021DB1FFDCA0>

    def test_tavily_validation(monkeypatch):
        # Tavily requires an API key when chosen
        monkeypatch.setenv("SEARCH_PROVIDER", "tavily")
        monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    
        # No API key provided for tavily should raise validation error
>       with pytest.raises(ValidationError, match="tavily_api_key"):
E       Failed: DID NOT RAISE <class 'pydantic_core._pydantic_core.ValidationError'>

tests\test_config.py:22: Failed
________________________ test_llm_provider_validation _________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000021DB1F06330>

    def test_llm_provider_validation(monkeypatch):
        # Testing Gemini requirements
        monkeypatch.setenv("LLM_PROVIDER", "gemini")
    
>       with pytest.raises(ValidationError, match="google_api_key"):
E       Failed: DID NOT RAISE <class 'pydantic_core._pydantic_core.ValidationError'>

tests\test_config.py:33: Failed
________________________ test_ddg_provider_real_search ________________________

    @pytest.mark.asyncio
    async def test_ddg_provider_real_search():
        provider = DuckDuckGoProvider(max_results=1)
        results = await provider.search("LangGraph test search", max_results=1)
>       assert len(results) > 0
E       assert 0 > 0
E        +  where 0 = len([])

tests\test_execution_layer.py:13: AssertionError
============================== warnings summary ===============================
C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\dateutil\tz\tz.py:37
  C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\dateutil\tz\tz.py:37: DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.fromtimestamp(timestamp, datetime.UTC).
    EPOCH = datetime.datetime.utcfromtimestamp(0)

C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\pydantic\_internal\_config.py:323
  C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\pydantic\_internal\_config.py:323: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
    warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning)

C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\traceloop\sdk\datasets\datasets.py:7
  C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\traceloop\sdk\datasets\datasets.py:7: DeprecationWarning: 
  Pyarrow will become a required dependency of pandas in the next major release of pandas (pandas 3.0),
  (to allow more performant data types, such as the Arrow string type, and better interoperability with other libraries)
  but was not found to be installed on your system.
  If this would cause problems for you,
  please provide us feedback at https://github.com/pandas-dev/pandas/issues/54466
          
    import pandas as pd

tests/test_execution_layer.py::test_ddg_provider_real_search
  D:\deep research project\deep-research-clone\src\utils\web_utils.py:269: RuntimeWarning: This package (`duckduckgo_search`) has been renamed to `ddgs`! Use `pip install ddgs` instead.
    ddgs = DDGS()

tests/test_execution_layer.py::test_insight_extraction
  C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages\google\genai\_api_client.py:927: DeprecationWarning: Inheritance class AiohttpClientSession from ClientSession is discouraged
    class AiohttpClientSession(aiohttp.ClientSession):  # type: ignore[misc]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED tests/test_agents.py::test_searcher - assert 0 == 1
FAILED tests/test_agents.py::test_synthesizer - AttributeError: 'list' object...
FAILED tests/test_app.py::test_start - TypeError: object MagicMock can't be u...
FAILED tests/test_app.py::test_start_research - TypeError: object MagicMock c...
FAILED tests/test_app.py::test_start_research_error - TypeError: object Magic...
FAILED tests/test_config.py::test_default_config - AssertionError: assert 'ge...
FAILED tests/test_config.py::test_tavily_validation - Failed: DID NOT RAISE <...
FAILED tests/test_config.py::test_llm_provider_validation - Failed: DID NOT R...
FAILED tests/test_execution_layer.py::test_ddg_provider_real_search - assert ...
================== 9 failed, 31 passed, 5 warnings in 25.05s ==================


```