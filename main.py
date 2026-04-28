
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
import httpx
from datetime import datetime, timezone

app = FastAPI()


@app.exception_handler(Exception)
def custom_exception_handler(request: Request, obj: Exception):
   return JSONResponse(
      status_code = 500,
      content = {"message": "Upstream or server failure"}
   )

@app.exception_handler(RequestValidationError)
def format_handler(request: Request, obj: RequestValidationError):
   return JSONResponse(
      status_code = 422,
      content = {"message": "Name is not a string"}
   )




@app.get("/api/classify/")

async def genderize(name: str | None = None):
   if  name is None:
      raise HTTPException(status_code = 400, detail = "Missing or empty name parameter")
   # Step two is to call the genderize API
   async with httpx.AsyncClient() as client:
      response = await client.get(f"https://api.genderize.io?name={name}")
      r = response.json()
      
   # Step three is to process the response
   names = r['name']
   gender = r['gender']
   probability = r['probability']
   sample_size = r['count']
   is_confident =( probability >= 0.7) and (sample_size >= 100)
   processed_at =  datetime.now(timezone.utc).isoformat()
   processed_data = {
      "status": "success",
   "data": {
     "name": names,
     "gender": gender,
     "probability": probability,
     "sample_size": sample_size,
     "is_confident": is_confident,
     "processed_at": processed_at
   }
   }

   if gender is None or sample_size==0:
      raise HTTPException(status_code=422, detail= "No prediction available for the provided name")
   
   return JSONResponse(status_code=200, content=processed_data)





