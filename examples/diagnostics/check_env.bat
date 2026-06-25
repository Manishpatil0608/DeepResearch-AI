pip list > env_check.txt 2>&1
echo --- >> env_check.txt
pip show langchain-openai >> env_check.txt 2>&1
echo --- >> env_check.txt
pip show langgraph >> env_check.txt 2>&1
echo --- >> env_check.txt
pip show chainlit >> env_check.txt 2>&1
echo --- >> env_check.txt
pip show ddgs >> env_check.txt 2>&1
echo --- >> env_check.txt
pip show tavily-python >> env_check.txt 2>&1
echo --- >> env_check.txt
python -c "from langchain_openai import ChatOpenAI; print('OPENAI_OK')" >> env_check.txt 2>&1
echo --- >> env_check.txt
python -c "from ddgs import DDGS; print('DDGS_OK')" >> env_check.txt 2>&1
echo --- >> env_check.txt
python -c "import chainlit; print('CHAINLIT_OK')" >> env_check.txt 2>&1
echo --- >> env_check.txt
python -c "import langgraph; print('LANGGRAPH_OK')" >> env_check.txt 2>&1
echo --- >> env_check.txt
pytest -v >> env_check.txt 2>&1
