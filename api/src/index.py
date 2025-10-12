from fastapi import FastAPI
from pydantic import BaseModel, field_validator
from database import supabase

app = FastAPI()

#@app.get("/")
#def read_root():
#    return {"Python": "on Vercel"}

#creating board user inputs
class BoardCreate(BaseModel):
    name: str
    private: bool
    password: str | None = None

#checks for password if board is private
    @field_validator("password", mode="after")
    def validate_password(cls, password, info):
        if info.data.get("private") and not password:
            raise ValueError("Password required for private boards")
        return password

#creating notes user inputs
class NoteCreate(BaseModel):
    board_id: int
    content: str
    x: int
    y: int

#creates board
@app.post("/boards")
def create_board(board: BoardCreate):
    response = supabase.table("Boards").insert(board.model_dump()).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#creates note
@app.post("/notes")
def create_note(note: NoteCreate):
    response = supabase.table("Notes").insert(note.model_dump()).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#get boards, might be useful???
@app.get("/boards")
def get_boards():
    response = supabase.table("Boards").select("id, name, private").execute()
    if response.error:
        return {"error": response.error.message}
    return response.data

#get board by id
@app.get("/boards/id/{id}")
def get_board_by_id(id: int):
    response = supabase.table("Boards").select("id, name, private").eq("id", id).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#get board by name
@app.get("/boards/name/{name}")
def get_board_by_name(name: str):
    response = supabase.table("Boards").select("id, name, private").eq("name", name).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#get all notes for a board
@app.get("/notes/{board_id}")
def get_notes(board_id: int):
    response = supabase.table("Notes").select("*").eq("board_id", board_id).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data

#update board class
class BoardUpdate(BaseModel):
    name: str | None = None
    private: bool | None = None
    password: str | None = None

#edit board (by id)
@app.put("/boards/{id}")
def edit_board(id: int, board: BoardUpdate):
    response = supabase.table("Boards").update(board.model_dump(exclude_unset = True)).eq("id", id).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#update note class
class NoteUpdate(BaseModel):
    content: str | None = None
    x: int | None = None
    y: int | None = None

#edit note
@app.put("/notes/{id}")
def edit_note(id: int, note: NoteUpdate):
    response = supabase.table("Notes").update(note.model_dump(exclude_unset = True)).eq("id", id).execute()
    if response.error:
        return {"error": response.error.message}
    return response.data[0]

#delete board
@app.delete("/boards/{id}")
def delete_board(id: int):
    response = supabase.table("Boards").delete().eq("id", id).execute()
    if response.error:
        return {"error": response.error.message}
    return {"message": "board deleted successfully"}

#delete note
@app.delete("/notes/{id}")
def delete_note(id: int):
    response = supabase.table("Notes").delete().eq("id", id).execute()
    if response.error:
        return {"error": response.error.message}
    return {"message": "note deleted successfully"}

