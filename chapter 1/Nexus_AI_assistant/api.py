from fastapi import FastAPI      #FastAPI is a framework we are importing
app = FastAPI()                  #app is an instance of FastAPI


@app.get("/")                    #@ = Python decorate syntax ,.get()=register endpoint
def home():                      #function handling request ,executed by fastAPI
    return {"message": "Welcome to Nexus AI Assistant"}
