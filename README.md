# GitHub Repository Analyser 💡

A **Naive RAG (Retrieval-Augmented Generation)** based project built using **LangChain 🦜🔗, Groq 🤖, and Hugging Face 🤗**.

This project allows users to analyse GitHub repositories by providing their repository name in the `owner/repository` format. Once the repository has been processed using a RAG architecture, users can ask questions about its codebase, and the LLM generates answers based on the retrieved context.

## 🌐 Live Demo

You can try the application directly without installing anything on your system:

🚀 **[GitHub Repository Analyser – Live Demo](https://git-repo-analyser.streamlit.app/)**

### ⚠️ Important Note About the Demo

The application is deployed on **Streamlit Community Cloud**, which provides limited CPU resources for running applications.

As a result, repository loading, document processing, embedding generation, and vector database creation may take some time.

**Kindly be patient while the repository is being analysed.** The loading time may vary depending on the size of the repository and the number of files being processed.

Thank you for your patience and understanding! ❤️

## Implementation and Approach ✒️

The project follows these steps:

1. **Document Loading:** Load the supported files present in the GitHub repository using LangChain document loaders.

2. **Document Splitting:** Split the loaded documents recursively into smaller chunks. Different splitting techniques are used depending on the programming language.

3. **Text Embedding:** Convert the document chunks into vector embeddings using Hugging Face embedding models.

4. **Separate Vector Databases:** Store the embeddings in separate vector databases based on their programming language.

   **Why separate vector databases?**

   Different programming languages have different syntax, structures, and code organization. Using language-specific splitting techniques and separate vector databases helps improve the relevance and quality of retrieved context.

5. **Context Retrieval:** Use `ContextualCompressionRetriever` to retrieve relevant information from the vector databases and filter the retrieved context.

6. **Tool Selection:** Use an LLM with tool calling to select the relevant language-specific vector database based on the user's query.

7. **Answer Generation:** Pass the retrieved context along with the user's query to the chat LLM powered by Groq, which generates an answer based on the available context.

## How to Run on Your System 🤔

Follow these steps to get the project running locally:

### 1. Clone the Repository

Clone this repository onto your local system:

```bash
git clone https://github.com/adv1707/GitHub-Repository-Analyser.git
```

Navigate to the project directory:

```bash
cd GitHub-Repository-Analyser
```

### 2. Create a Virtual Environment

Create a virtual environment to manage project dependencies:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

Install all the required libraries:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables 🔑

This project supports two methods of loading API keys depending on where the application is running.

**For Local Development:**

Create a `.env` file in the root directory of the project and add the following API keys:

```env
api_key=your_github_personal_access_token
groq_key=your_groq_api_key
groq_chat_key=your_groq_chat_api_key
```

**For Streamlit Cloud Deployment:**

If you are using the live demo or deploying the application through Streamlit Community Cloud, configure the following secrets in your application's Streamlit Secrets settings:

```toml
api_key = "your_github_personal_access_token"
groq_key = "your_groq_api_key"
groq_chat_key = "your_groq_chat_api_key"
```

**Purpose of Each API Key:**

- `api_key` – GitHub Personal Access Token used to access repository files.
- `groq_key` – Groq API key used by the retrieval LLM for tool selection and contextual compression.
- `groq_chat_key` – Groq API key used by the chat LLM to generate final responses.

**Note:** The application automatically checks Streamlit Secrets first and falls back to environment variables if the secret is unavailable.

Keep your API keys private. Never upload your `.env` file or expose your API keys publicly. Make sure `.env` is included in your `.gitignore` file.

### 5. Run the Application 🚀

Start the Streamlit application using:

```bash
streamlit run app.py
```

Once the application starts, open the local URL displayed in your terminal to access the interface.

## How to Use the Application ⚡

1. Enter the GitHub repository in the `owner/repository` format.
2. Click on the **Analyse** button to begin processing the repository.
3. The application loads the supported files from the GitHub repository.
4. Documents are split, converted into embeddings, and stored in their respective vector databases.
5. Once the analysis is complete, enter your question in the query section.
6. The LLM selects the relevant vector database using tool calling.
7. The RAG pipeline retrieves and compresses relevant context.
8. The chat LLM generates an answer based on the retrieved repository information.

## Tech Stack 🛠️

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and user interface |
| LangChain | Building the RAG pipeline |
| Groq | LLM inference and tool calling |
| Hugging Face | Text embedding models |
| ChromaDB | Vector database |
| GitHub API | Accessing repository files |

## Limitations ⚠️

- The quality of generated answers depends on the availability and relevance of retrieved context.
- The application can only analyse files supported by its document loaders and file filters.
- Repository processing time depends on the size and number of files.
- The LLM may generate inaccurate answers if sufficient relevant context is not retrieved.
- The deployed demo may take longer to process repositories due to limited computational resources.

## Future Improvements 🔮

- Implement better retrieval strategies to improve context relevance.
- Add support for more programming languages and file formats.
- Optimize repository processing and vector database creation.
- Experiment with different embedding models and retrieval techniques.
- Rather than using API we could use local models with fast Api that will save use from rate_limit_exceeded error 

---

**If you find this project interesting, don't forget to ⭐ the repository!** ❤️
