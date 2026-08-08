from fastapi import FastAPI
app=FastAPI(title="Customer Retention Intelligence API")

@app.get("/")
def root():
    return{
        "message": "Customer Retention Intelligence API is running"
    }