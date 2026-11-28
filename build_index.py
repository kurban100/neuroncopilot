import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings, StorageContext, load_index_from_storage
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding


#PERSIST_DIR = "D:\\Neuron_Copilot_Demo\\storage"
PERSIST_DIR = "./storage"
#DATA_PATH = "D:\\Neuron_Copilot_Demo\\lectures"
DATA_PATH = "./lectures"

# Desktop GPU settings (can handle larger batches)
Settings.embed_batch_size = 128  # GPU can handle this
Settings.llm = Ollama(model="qwen2.5:0.5b", request_timeout=360.0)
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

print("✓ Models configured for Desktop GPU")

if not os.path.exists(PERSIST_DIR):
    print("Indexing 8 folders on Desktop GPU...")
    
    documents = SimpleDirectoryReader(
        input_dir=DATA_PATH,
        recursive=True
    ).load_data()
    
    print(f"Loaded {len(documents)} documents")
    
    index = VectorStoreIndex.from_documents(documents, show_progress=True)
    index.storage_context.persist(persist_dir=PERSIST_DIR)
    print("✓ Index saved to USB!")
else:
    print("Loading existing index...")
    storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
    index = load_index_from_storage(storage_context)

query_engine = index.as_query_engine(llm=Settings.llm)
print("🚀 DEMO READY")