from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class NabeatsuResult(BaseModel):
    number: int
    message: str


@app.get("/nabeatsu", response_model=list[NabeatsuResult])
def get_nabeatsu():
    results = []

    for number in range(1, 41):
        if number % 3 == 0 or "3" in str(number):
            message = "オモロ～ワールド～！"
        else:
            message = "Hello World!"

        results.append(NabeatsuResult(number=number, message=message))

    return results