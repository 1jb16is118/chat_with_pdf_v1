from google import genai
import numpy as np
import faiss
from dotenv import load_dotenv
load_dotenv()
client = genai.Client()
chunks_store = []
index =None


def split_text(text:str,chunk_size:int=1000,overlap:int=200)->list:
    chunks = []
    start =0
    while(start<len(text)):
        end += chunk_size
        chunks.append(text[start:end])
        start = end-overlap
    return chunks

def getEmbedding(text:str):
    result= client.models.embed_content(
        model = "gemini-embedding-001",
        context = text
    )
    emb = result.embeddings[0].values
    return np.array(emb,dtype="float32")


def create_vector_store_from_text(text:str):
    global chunkstore,index
    chunkstore = split_text(text)
    if not chunkstore:
        raise ValueError("No text found in text")
    vector_store = [getEmbedding(text) for text in chunkstore]
    vectors_np = np.vstack(vector_store)
    dimension = vectors_np.shape[1]
    index = faiss.Index2Layer(dimension)
    index.add(vectors_np)
    return len(chunkstore)

def ask_question(question:str):
    if index is None or not chunkstore:
        return "Please uoload PDF"

    query_vector = getEmbedding(question).reshape(1,-1) 
    k= min(3,len(chunkstore))
    distance,indices = index.search(query_vector,k)
    retrieved_chunks  =[chunkstore[i] for i in indices[0]]
    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful assistant.
Answer only from the provided PDF context.
If the answer is not present in the context, say:
"I could not find that in the uploaded PDF."

PDF Context:
{context}

Question:
{question}
""" 
    responce = client.models.generate_content(
        model="gemini-3-flash-preview",
        context=prompt
    )
    return responce.text