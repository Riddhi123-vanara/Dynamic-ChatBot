from langchain.text_splitter import RecursiveCharacterTextSplitter

def preprocess_document(doc):
   if not isinstance(doc, str):
      return ""
   return doc.lower().strip()

def preprocess_documents(docs):
   splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
   chunks = []
   for doc in docs:
      clean_doc = preprocess_document(doc)
      if clean_doc:
         chunks.extend(splitter.split_text(clean_doc))
   return chunks