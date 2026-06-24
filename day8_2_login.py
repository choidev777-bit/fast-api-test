from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],  # React 개발 서버만 허용(허용할 출처)

    allow_credentials=True,  #(인증정보 허용, 쿠키, jWT토큰 등등)

    allow_methods=["*"],     #허용할 HTTP메서드(get, post, patch, put, delete)

    allow_headers=["*"],     #허용할 http헤더(Content-Type, Authorization)

)


class LoginRequest(BaseModel):
    userid: str
    password: str

@app.post("/login")
async def post_login(data: LoginRequest):
    if data.userid != "user":
        return {"message": "로그인 실패"}
    elif data.password != "1234":
        return {"message": "비밀번호가 다릅니다"}
    else:
        return {"message": "로그인 성공"}