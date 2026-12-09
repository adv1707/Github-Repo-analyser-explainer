from langchain_community.document_loaders import GithubFileLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter,Language
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors.chain_extract import LLMChainExtractor
import prompts 
import streamlit as st
import dotenv
import os

dotenv.load_dotenv()

def get_key(key):
    try:
        return st.secrets[key]
    except (KeyError, FileNotFoundError):
        return os.getenv(key)


#Prompts
Retrieving_prompt = prompts.TOOL_SELECTION_PROMPT
Chat_prompt = prompts.MAIN_PROMPT
output_prompt = prompts.OUTPUT_PROMPT


# Creating all Models and parser
retriever_api = get_key("groq_key")
chat_api = get_key("groq_chat_key")
embedding_api = get_key("gemini_key")
retriever_llm = ChatGroq(
    model="openai/gpt-oss-120b",api_key=retriever_api)
chat_llm = ChatGroq(
    api_key=chat_api,model="openai/gpt-oss-120b")
embedder = HuggingFaceEmbeddings(model="google/embeddinggemma-2")
parser = StrOutputParser()

def info_gathering(repo):

# All loaders 
    api = get_key("api_key")
    loader_python = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".py", ".pyw", ".pyi", ".pyx")))
    loader_java = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".java")))
    loader_c = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".c", ".h", ".cpp", ".cc", ".cxx",".hpp", ".hh", ".hxx")))
    loader_cpp = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".cpp",".cxx",".hpp")))
    loader_js = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".js", ".mjs", ".cjs", ".jsx")))
    loader_readme = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".md", ".rst", ".txt",".pdf")))
    loader_web = GithubFileLoader(repo=repo,access_token=api,file_filter=lambda file_path: file_path.endswith((".html", ".htm", ".css")))

    # Loading RAW data
    readme = loader_readme.load()
    py = loader_python.load()
    java = loader_java.load()
    c = loader_c.load()
    web = loader_web.load()
    js = loader_js.load()
    cpp = loader_cpp.load()

    # List containing all language types along with its Data file
    langs = [[Language.PYTHON,py],[Language.CPP,cpp],[Language.JAVA,java],[Language.JS,js],[Language.C,c],[Language.HTML,web],[Language.MARKDOWN,readme]]

    # All vector stores for different type of Data
    vector_python = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="python_data")
    vector_java = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="java_data")
    vector_c = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="c_data")
    vector_cpp = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="cpp_data")
    vector_js = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="js_data")
    vector_readme = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="markdown_data")
    vector_web = Chroma(embedding_function=embedder,persist_directory="./chroma_db",collection_name="html_data")
    stores = [vector_python,vector_cpp,vector_java,vector_js,vector_c,vector_web,vector_readme]


# Spliting the Docs simultaneously Adding them to respective vector store 
    for i in range(7):
        stores[i].reset_collection()
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=langs[i][0],
            chunk_size = 2500,
            chunk_overlap = 250
        )
        docs = splitter.split_documents(langs[i][1])
        if docs:
            stores[i].add_documents(docs)
            
    
        
    return stores

def context_retrieving(user_query,stores):

    # All Retrieving functions
    base_compressor = LLMChainExtractor.from_llm(llm=retriever_llm)

    def f_py(vector_python):
        base_retriever= vector_python.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_cpp(vector_cpp):
        base_retriever=  vector_cpp.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_c(vector_c):
        base_retriever=  vector_c.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_java(vector_java):
        base_retriever=  vector_java.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_js(vector_js):
        base_retriever=  vector_js.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_web(vector_web):
        base_retriever=  vector_web.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)
    def f_readme(vector_readme):
        base_retriever=  vector_readme.as_retriever(search_type="mmr",search_kwargs={"k":5})
        retriever = ContextualCompressionRetriever(base_compressor=base_compressor,base_retriever=base_retriever)
        return retriever.invoke(user_query)

    # All tools setting along with binding it to LLM
    tools = [
        Tool(name="Python_files_Vector_Database",
                func=lambda x:f_py(stores[0]),
                description="This tool just retrieves all important docs relevant from Python vector DataBase"),
        Tool(name="C++_files_Vector_Database",
                func=lambda x:f_cpp(stores[1]),
                description="This tool just retrieves all important docs relevant from C++ vector DataBase"),
        Tool(name="C_files_Vector_Database",
                func=lambda x:f_c(stores[4]),
                description="This tool just retrieves all important docs relevant from C vector DataBase"),
        Tool(name="Java_files_Vector_Database",
                func=lambda x:f_java(stores[2]),
                description="This tool just retrieves all important docs relevant from Java vector DataBase"),
        Tool(name="Javascript_files_Vector_Database",
                func=lambda x:f_js(stores[3]),
                description="This tool just retrieves all important docs relevant from Javascript vector DataBase"),
        Tool(name="Html_files_Vector_Database",
                func=lambda x:f_web(stores[5]),
                description="This tool just retrieves all important docs relevant from Html vector DataBase"),
        Tool(name="Readme/Markdown/text_files_Vector_Database",
                func=lambda x:f_readme(stores[6]),
                description="This tool just retrieves all important docs relevant from markdown/readme/txt file vector DataBase")
        
        ]
    
    tool_llm = retriever_llm.bind_tools(tools)

# Document concatenating function
    def joiner(documents):
        return "\n\n\n".join(page.page_content for page in documents)

    def tool_calls(llm_output):
        return llm_output.tool_calls

    # Context maker function
    def context_maker(r):
        context = []
        for t in r:
            if(t['name']=="Python_files_Vector_Database"):
                context.append(joiner(tools[0].invoke(user_query)))
            elif(t["name"]=="C++_files_Vector_Database"):
                context.append(joiner(tools[1].invoke(user_query)))
            elif(t["name"]=="C_files_Vector_Database"):
                context.append(joiner(tools[2].invoke(user_query)))
            elif(t["name"]=="Java_files_Vector_Database"):
                context.append(joiner(tools[3].invoke(user_query)))    
            elif(t["name"]=="Javascript_files_Vector_Database"):
                context.append(joiner(tools[4].invoke(user_query)))
            elif(t["name"]=="Html_files_Vector_Database"):
                context.append(joiner(tools[5].invoke(user_query)))
            elif(t["name"]=="Readme/Markdown/text_files_Vector_Database"):
                context.append(joiner(tools[6].invoke(user_query)))
        return "\n\n".join(context)


    # All Chains 
    context_chain = Retrieving_prompt | tool_llm | RunnableLambda(tool_calls) |RunnableLambda(context_maker) 
    final_context = context_chain.invoke(user_query)
    main_chain = Chat_prompt | chat_llm | parser | output_prompt | chat_llm | parser
    input_dict = {"context":final_context,"query":user_query}

    return main_chain.invoke(input_dict)
