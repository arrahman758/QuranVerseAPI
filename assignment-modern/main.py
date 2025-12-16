'''from fastapi import FastAPI
app=FastAPI(Title =" this is basic fastapi and uv virtual practice ")


@app.get('/')
def main():
    return {"message": "Hello from assignment-modern! Server is up and running."}
@app.post('/greet')
def Greet_user():

    return {"status": "success", "data": "Greeting processed!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)'''


from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI is working"}

@app.get("/about")
def about():
    return {"name": "sanaullah"}

@app.get("/contact")
def contact():
    return {"cell_no": "03400176595"}

@app.get("/about-us")
def about_us():
    return {
        "name": "Sanaullah",
        "age": 24,
        "subject": "Python",
        "class": "ISDP",
        "teacher": "Ali Raheel"
    }

@app.get("/blog/{user_name}")
def blog_page(user_name: str):
    return {"page": "blog page", "user_name": user_name}