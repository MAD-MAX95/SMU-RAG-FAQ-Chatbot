from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model=SentenceTransformer('all-MiniLM-L6-v2')

def retrieve_documents(query,model,index,documents,k=3):
  query_emb=model.encode([query])
  query_emb=np.asarray(query_emb,dtype='float32')

  faiss.normalize_L2(query_emb)

  scores,indices=index.search(query_emb,k)

  retrieved_docs=[documents[i] for i in indices[0]]

  return retrieved_docs,scores[0]

