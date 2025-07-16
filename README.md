## Question Answering App

Built a question answering app based on a private dataset. Converted into vector embeddings and stored in MongoDB. Then retrieved relevant documents from the database and generated a response using gemini model with context.

<!-- example atlas vector search json script
{
  "mappings": {
    "dynamic": true,
    "fields": {
      "embeddings" :
        {
          "dimensions": 384,
          "similarity": "cosine",
          "type": "knnVector"
        }
    }
  }
} -->