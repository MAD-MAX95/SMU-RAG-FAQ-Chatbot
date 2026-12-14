def create_documents(df):
  documents=[]

  for idx,row in df.iterrows():
    question=str(row['question']).strip()
    answer=str(row['answer']).strip()

    text=f"Question: {question}\nAnswer: {answer}"

    document={
      'text':text,
      'metadata':{
        'id':idx,
        'question':question
      }
    }

    documents.append(document)
  return documents