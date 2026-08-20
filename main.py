import os
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pyngrok import ngrok
from llama_cpp import Llama

app = FastAPI()

# Model ko start hote hi load kar lenge taaki execution fast ho
print("Loading AI Model...")
llm = Llama(model_path="./qwen.gguf", n_ctx=2048, n_threads=4)
print("Model Loaded Successfully!")

@app.get("/process")
def process_data():
    # Yahan par AI ka inference ya processing logic aayega
    # Final output strictly JSON format me bind karke bhej rahe hain
    
    result = {
        "project": "Anysnap",
        "status": "success",
        "model": "qwen-image-edit",
        "message": "API is active and ready to process requests.",
        "data": {} 
    }
    
    return JSONResponse(content=result)

if __name__ == "__main__":
    # Ngrok ka setup
    ngrok_token = os.environ.get("NGROK_AUTHTOKEN")
    if ngrok_token:
        ngrok.set_auth_token(ngrok_token)
        public_url = ngrok.connect(8000)
        print(f"\n=========================================")
        print(f"ANYSNAP PUBLIC API URL: {public_url.public_url}")
        print(f"=========================================\n")
    else:
        print("ERROR: NGROK_AUTHTOKEN secrets me nahi mila!")

    # Server start karna
    uvicorn.run(app, host="0.0.0.0", port=8000)
