from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from supabase import create_client
from datetime import date


url = "https://qyqqsvodoyrreedgxqrb.supabase.co"
key = "sb_publishable_pm_KSTHkjHhQMRqhh1gY2g_Zg5Yeqqo"

db = create_client(url, key)

app = FastAPI(title="Library Management System")



class Book(BaseModel):
    book_name: str


@app.post("/books")
def create_book(book: Book):
    result = db.table("books").insert({
        "book_name": book.book_name
    }).execute()
    return {"message": "Book created", "data": result.data}


@app.get("/books")
def get_books():
    result = db.table("books").select("*").execute()
    return result.data


class IssueBook(BaseModel):
    book_name: str
    issued_date: date


class ReturnBook(BaseModel):
    collected_date: date


@app.post("/transactions/issue")

def issue_book(book_id: int, student_id: int):
    # get book name from BOOKS table
    result = db.table("books").select("*").eq("id", book_id).execute()
    
    book = result.data[0]

    if not book:
        return JSONResponse({"message": "Book not found"})

    db.table("book_transactions").insert({
        "book_name": book["book_name"],
        "student_id": student_id,
        "book_id": book_id
        
    }).execute()

    return JSONResponse({"message": "Book issued successfully"})
        
   


@app.get("/transactions")
def get_transactions():
    result = db.table("book_transactions").select("*").execute()
    return result.data


@app.put("/transactions/issue")
def update_issue(book_id:int, student_id:int):
    result = db.table("book_transactions").update({
        "student_id":student_id
    }).eq("book_id",book_id).execute()
    
    
    return {"message": "Book returned", "data": result.data}


@app.delete("/transactions/delete")
def delete_transaction(book_id: int):
    db.table("book_transactions").delete().eq("book_id",book_id).execute()
    return JSONResponse({"message": "Transaction deleted"})
