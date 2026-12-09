from config import app

@app.get("/")
def read_root():
    return {"Hello": "Mommy's Little Helper!"}

