\# Personal AI Assistant



A terminal-based AI personal assistant built with Python, LangChain, LangGraph, and Claude. It can answer questions, perform calculations, retrieve current weather and time information, and search a local knowledge base using RAG.



\## Features



\- \*\*AI Chat:\*\* Communicate with Claude using natural language.

\- \*\*Calculator:\*\* Solve mathematical expressions safely.

\- \*\*Time Tool:\*\* Get the current date and time in the Tashkent timezone.

\- \*\*Weather Tool:\*\* Retrieve current weather information for a city using Open-Meteo.

\- \*\*RAG Knowledge Base:\*\* Search local documents using semantic similarity.

\- \*\*Conversation Memory:\*\* Maintain conversation context during the current terminal session.



\## Technologies



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Claude Haiku | Large Language Model (LLM) |

| LangChain | LLM and tool integration |

| LangGraph | Agent workflow orchestration |

| HuggingFace | Text embedding model |

| ChromaDB | Vector database |

| Sentence Transformers | Text embeddings |

| Open-Meteo | Weather data |

| python-dotenv | Environment variable management |



\## Project Structure



```text

personal-ai-assistant/

├── tools/

│   ├── calculator.py

│   ├── time\_tool.py

│   └── weather.py

├── rag/

│   ├── ingestion.py

│   └── retriever.py

├── knowledge\_base/

│   └── assistant\_guide.txt

├── .chroma/

├── app.py

├── agent.py

├── config.py

├── .env.example

├── .gitignore

├── requirements.txt

└── README.md

```



\## Architecture



The project uses LangGraph to manage the AI agent workflow.



1\. The user sends a message through the terminal.

2\. The agent receives the message and sends it to Claude.

3\. Claude decides whether a tool is needed.

4\. LangGraph routes the request to the appropriate tool.

5\. The tool executes the requested operation.

6\. The result is returned to Claude.

7\. Claude generates the final response.



\## Available Tools



\- `calculator\_tool` — performs mathematical calculations.

\- `time\_tool` — retrieves the current date and time.

\- `weather\_tool` — retrieves weather information.

\- `knowledge\_search` — searches the local knowledge base.



\## RAG Workflow



The Retrieval-Augmented Generation (RAG) system works as follows:



1\. Loads documents from the `knowledge\_base` directory.

2\. Splits documents into smaller text chunks.

3\. Converts text chunks into numerical embeddings using `all-MiniLM-L6-v2`.

4\. Stores embeddings in ChromaDB.

5\. Retrieves relevant chunks using semantic similarity.

6\. Provides retrieved information to the AI agent.



\## Conversation Memory



The application maintains conversation history during the current terminal session. This allows the assistant to use previous messages as context when answering follow-up questions.



Conversation history is not permanently stored between application restarts.



\## Installation



\### 1. Clone the repository



```bash

git clone <your-repository-url>

cd personal-ai-assistant

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the environment



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

python -m pip install -r requirements.txt

```



\### 5. Configure environment variables



Create a `.env` file in the project root:



```env

ANTHROPIC\_API\_KEY=your\_anthropic\_api\_key

```



Replace the placeholder with your own API key. Never share or commit your `.env` file.



\### 6. Build the knowledge base



```bash

python -m rag.ingestion

```



\## Run the Application



```bash

python app.py

```



To exit the application:



```text

exit

```



\## Example Questions



```text

Hello!



What is 125 multiplied by 8?



What time is it in Tashkent?



What is the current weather in Tashkent?



How does RAG work in this project?



What is my favorite number?

```



\## Current Limitations



\- Conversation memory is available only during the current session.

\- The application requires an active internet connection for Claude API and weather requests.

\- The knowledge base currently uses local text documents.

\- The application runs through a terminal interface.



\## Future Improvements



\- Persistent conversation memory.

\- Support for additional document formats.

\- More AI tools and integrations.

\- A graphical user interface.

\- Improved RAG retrieval and document management.



\## Author



\*\*Imona\*\*



Artificial

