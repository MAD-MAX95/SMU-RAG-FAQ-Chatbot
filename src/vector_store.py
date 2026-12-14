import faiss
import numpy as np
def create_vector_store(embeddings):
  embeddings=np.asarray(embeddings,dtype='float32')
  dimension=embeddings.shape[1]
  faiss.normalize_L2(embeddings)
  index=faiss.IndexFlatIP(dimension)
  index.add(embeddings)

  return index