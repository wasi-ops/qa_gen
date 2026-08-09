# from fastapi import FastAPI, Form, Request, Response, File, Depends, HTTPException, status
# from fastapi.responses import RedirectResponse
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates
# from fastapi.encoders import jsonable_encoder
# import uvicorn
# import os
# import aiofiles
# import json
# import csv
# from src.helper import llm_pipeline


# app = FastAPI()
# app.mount("/static", StaticFiles(directory="static"), name="static")

# templates = Jinja2Templates(directory="templates")


# @app.get("/")
# async def index(request: Request):
#     return templates.TemplateResponse("index.html", {"request": request})


# @app.post("/upload")
# async def chat(request: Request, pdf_file: bytes = File(), filename: str = Form(...)):
#     base_folder = 'static/docs/'
#     if not os.path.isdir(base_folder):
#         os.mkdir(base_folder)
#     pdf_filename = os.path.join(base_folder, filename)

#     async with aiofiles.open(pdf_filename, 'wb') as f:
#         await f.write(pdf_file)
 
#     response_data = jsonable_encoder(json.dumps({"msg": 'success',"pdf_filename": pdf_filename}))
#     res = Response(response_data)
#     return res


# def get_csv(file_path):
#     answer_generation_chain, ques_list = llm_pipeline(file_path)
#     base_folder = 'static/output/'
#     if not os.path.isdir(base_folder):
#         os.mkdir(base_folder)
#     output_file = base_folder+"QA.csv"
#     with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
#         csv_writer = csv.writer(csvfile)
#         csv_writer.writerow(["Question", "Answer"])  # Writing the header row

#         for question in ques_list:
#             print("Question: ", question)
#             answer = answer_generation_chain.run(question)
#             print("Answer: ", answer)
#             print("--------------------------------------------------\n\n")

#             # Save answer to CSV file
#             csv_writer.writerow([question, answer])
#     return output_file




# @app.post("/analyze")
# async def chat(request: Request, pdf_filename: str = Form(...)):
#     output_file = get_csv(pdf_filename)
#     response_data = jsonable_encoder(json.dumps({"output_file": output_file}))
#     res = Response(response_data)
#     return res



# if __name__ == "__main__":
#     uvicorn.run("app:app", host='0.0.0.0', port=8080, reload=True)
from fastapi import FastAPI, Request, Response, File, Form, UploadFile
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
import os
import aiofiles
import csv

from src.helper import llm_pipeline

app = FastAPI()

# Create required folders
os.makedirs("static/docs", exist_ok=True)
os.makedirs("static/output", exist_ok=True)
os.makedirs("templates", exist_ok=True)
os.makedirs("static", exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")


# -----------------------------
# Home page
# -----------------------------
@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# -----------------------------
# Upload PDF
# -----------------------------
@app.post("/upload")
async def upload_pdf(
    pdf_file: UploadFile = File(...),
    filename: str = Form(...)
):
    pdf_filename = os.path.join("static/docs", filename)

    async with aiofiles.open(pdf_filename, "wb") as f:
        content = await pdf_file.read()
        await f.write(content)

    return JSONResponse({
        "msg": "success",
        "pdf_filename": pdf_filename
    })


# -----------------------------
# Generate CSV
# -----------------------------
def get_csv(file_path: str):
    answer_generation_chain, ques_list = llm_pipeline(file_path)

    output_file = os.path.join("static/output", "QA.csv")

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(["Question", "Answer"])

        for question in ques_list:
            print(f"Question: {question}")

            # Modern LangChain
            result = answer_generation_chain.invoke({"query": question})

            if isinstance(result, dict):
                answer = result.get("result", str(result))
            else:
                answer = str(result)

            print(f"Answer: {answer}")
            print("-" * 50)

            csv_writer.writerow([question, answer])

    return output_file


# -----------------------------
# Analyze PDF
# -----------------------------
@app.post("/analyze")
async def analyze_pdf(pdf_filename: str = Form(...)):
    output_file = get_csv(pdf_filename)

    return JSONResponse({
        "output_file": output_file
    })


# -----------------------------
# Run server
# -----------------------------
if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8080,
        reload=True
    )