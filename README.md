# ✦ Veltrix AI

### Think. Connect. Execute.

Veltrix AI is an intelligent AI assistant powered by **LangChain and Google Gemini**. It can understand user requests, choose appropriate tools, execute tasks, and provide meaningful responses through an interactive Streamlit interface.

## ✨ Features

- **Web Search:** Search the internet for current information, research, and news.
- **Calculator:** Perform mathematical calculations accurately.
- **Python Executor:** Execute Python code for programming and basic data analysis.
- **Intelligent Tool Selection:** Automatically choose between available tools and direct responses.
- **Multi-step Execution:** Combine multiple tools to solve complex tasks.
- **Error Handling:** Handle execution errors and explain them to users.
- **Interactive UI:** Chat interface with conversation management, quick actions, and agent activity logs.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| LangChain | Agent framework |
| Google Gemini | Language model |
| Streamlit | User interface |
| DuckDuckGo Search | Web search |
| Python AST | Safe arithmetic expression evaluation |

## 📁 Project Structure

```text
Veltrix-AI/
│
├── app.py               # Streamlit application
├── agent.py             # LangChain agent configuration
├── tools.py             # Calculator and web search tools
├── python_executor.py   # Python code execution
├── requirements.txt     # Project dependencies
├── .gitignore           # Ignored files and secrets
└── README.md            # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/batta-vaishnavi/Veltrix-AI.git
cd Veltrix-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

Veltrix AI uses a LangChain agent powered by Google Gemini.

1. **User Request:** The user submits a question or task.
2. **Decision Making:** The LLM determines whether a tool is required.
3. **Tool Selection:** The agent selects the appropriate tool.
4. **Execution:** The selected tool performs the requested operation.
5. **Observation:** The agent receives and processes the tool result.
6. **Final Response:** The agent provides the answer through the Streamlit interface.

## 🔧 Available Tools

| Tool | Function |
|---|---|
| `calculator_tool` | Performs mathematical calculations |
| `web_search_tool` | Searches the web for information |
| `python_executor_tool` | Executes Python code and returns output |

## 🧪 Testing and Verification

The following tests were performed during development:

| Test | Expected Result | Status |
|---|---|---|
| Calculator: 2387 × 46 | 109802 | Passed |
| Fibonacci generation | First 10 numbers; sum = 88 | Passed |
| Web search | Search results with source links | Passed |
| Multi-step execution | Calculator followed by Python Executor | Passed |
| Error handling | Correctly handles ZeroDivisionError | Passed |
| Direct response | Answers without using tools | Passed |
| New Chat | Fresh conversation | Manually tested |

### Multi-step Execution Example

**User request:** Calculate 2387 × 46, then calculate 18% tax and add it to the original amount.

**Agent execution:**

- Calculator Tool: 109802
- Python Executor: Tax = 19764.36
- Final Total: 129566.36

Both tool calls were verified through the Agent Activity panel.

## 🎨 Interface

Veltrix AI features a futuristic dark interface with midnight navy, electric violet, and neon blue styling.

## 🔐 Security Note

The Python executor runs code in a separate process with a timeout and isolated Python mode. This is not a fully secure sandbox and should not be used to execute untrusted code in a production environment.

Keep API keys in environment variables and never commit secrets to GitHub.

## 👩‍💻 Author

**Vaishnavi Batta**

GitHub: [batta-vaishnavi](https://github.com/batta-vaishnavi)

---

**Veltrix AI — Think. Connect. Execute.**