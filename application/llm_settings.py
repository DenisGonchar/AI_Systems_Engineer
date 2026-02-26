from llama_index.core import Settings
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from dotenv import load_dotenv
import os 

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

Settings.llm = OpenAI(    
    api_key=OPENAI_API_KEY,
    model='gpt-4o-mini',
    temperature=0
)

Settings.embed_model = OpenAIEmbedding(
    api_key=OPENAI_API_KEY
    )

Settings.chunk_size = 512
Settings.chunk_overlap = 50
