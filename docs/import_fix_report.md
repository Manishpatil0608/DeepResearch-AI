# Import Defect Repair Report

## Installed Package Audit
### pip show duckduckgo-search
```
Name: duckduckgo_search
Version: 8.1.1
Summary: Search for words, documents, images, news, maps and text translation using the DuckDuckGo.com search engine.
Home-page: https://github.com/deedy5/duckduckgo_search
Author: deedy5
Author-email: 
License: MIT License
Location: C:\Users\manis\AppData\Local\Programs\Python\Python312\Lib\site-packages
Requires: click, lxml, primp
Required-by: 

```
### pip show ddgs
```
Not found
```
## Defect Repair
The environment contains `duckduckgo_search`. `ddgs` is the internal module name but it must be imported as `from duckduckgo_search import DDGS`.
I am modifying `src/utils/web_utils.py` and `tests/test_web_utils.py` to fix this.
