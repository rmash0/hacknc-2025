from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from database import supabase
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#creating board user inputs
class BoardCreate(BaseModel):
    name: str
    private: bool
    password: str | None = None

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

#update board class
class BoardUpdate(BaseModel):
    name: str | None = None
    private: bool | None = None
    password: str | None = None

#update note class
class NoteUpdate(BaseModel):
    content: str | None = None
    x: int | None = None
    y: int | None = None

# Test connection
@app.get("/test")
def test_connection():
    if supabase is None:
        return {"error": "Supabase not connected"}
    return {"status": "Connected to Supabase"}

# Creates board
@app.post("/boards")
def create_board(board: BoardCreate):
    try:
        response = supabase.table("Boards").insert(board.model_dump()).execute()
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Creates note
@app.post("/notes")
def create_note(note: NoteCreate):
    try:
        response = supabase.table("Notes").insert(note.model_dump()).execute()
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Get all boards
@app.get("/boards")
def get_boards():
    try:
        response = supabase.table("Boards").select("id, name, private").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Get board by id
@app.get("/boards/id/{id}")
def get_board_by_id(id: int):
    try:
        response = supabase.table("Boards").select("id, name, private").eq("id", id).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Board not found")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Get board by name
@app.get("/boards/name/{name}")
def get_board_by_name(name: str):
    try:
        response = supabase.table("Boards").select("id, name, private").eq("name", name).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Board not found")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Get all notes for a board
@app.get("/notes/{board_id}")
def get_notes(board_id: int):
    try:
        response = supabase.table("Notes").select("*").eq("board_id", board_id).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Edit board (by id)
@app.put("/boards/{id}")
def edit_board(id: int, board: BoardUpdate):
    try:
        response = supabase.table("Boards").update(board.model_dump(exclude_unset=True)).eq("id", id).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Board not found")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Edit note
@app.put("/notes/{id}")
def edit_note(id: int, note: NoteUpdate):
    try:
        response = supabase.table("Notes").update(note.model_dump(exclude_unset=True)).eq("id", id).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Note not found")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Delete board
@app.delete("/boards/{id}")
def delete_board(id: int):
    try:
        response = supabase.table("Boards").delete().eq("id", id).execute()
        return {"message": "board deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Delete note
@app.delete("/notes/{id}")
def delete_note(id: int):
    try:
        response = supabase.table("Notes").delete().eq("id", id).execute()
        return {"message": "note deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))