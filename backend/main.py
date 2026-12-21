from fastapi import FastAPI

app = FastAPI(
    title="TenantMind API",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to TenantMind"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}