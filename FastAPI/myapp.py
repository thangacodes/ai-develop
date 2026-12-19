from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

API_KEY = "12345ABCDEFXY"

@app.middleware("http")
async def check_api_key(request, call_next):
    key = request.headers.get("X-API_KEY")
    if key != API_KEY:
       return JSONResponse(status_code=401, content={"error": "Unauthorized"})
    return await call_next(request)

#Root endpoint

@app.get("/")
def welcome():
    return {"message": "Welcome to my FastAPI application!"}

@app.get("/user")
def user():
    return {
            "name": "Thangadurai",
            "age": 36,
            "LinkedIn": "https://www.linkedin.com/in/thangadurai350/",
            "GitHub": "https://github.com/thangacodes"
            }

@app.get("/user/{user_id}")
def user_profile(user_id: int):
    if(user_id == 1):
        return {
                "name": "Thangadurai",
                "age": 36,
                "LinkedIn": "https://www.linkedin.com/in/thangadurai350/",
                "GitHub": "https://github.com/thangacodes"
                }
    else:
        return {
                "name": "Thangadurai"+str(user_id),
                 "age": 36,
                 "LinkedIn": "https://www.linkedin.com/in/thangadurai350/",
                  "GitHub": "https://github.com/thangacodes"
                  }
class User(BaseModel):
    name: str
    age: int
    LinkedIn: str
    GitHub: str

users= []

@app.post("/users")
def create_user(user: User):
    users.append(user.dict())
    return {
            "message": "User added successfully",
            "total_users": len(users)}
