// src/lib/api.ts
const API_BASE = 'http://127.0.0.1:8000';

interface ApiRequestOptions extends RequestInit {
    headers?: Record<string, string>;
}

async function apiRequest(endpoint: string, options: ApiRequestOptions = {}): Promise<any> {
    const response = await fetch(`${API_BASE}${endpoint}`, {
        ...options,
        headers: {
            'Content-Type': 'application/json',
            ...options.headers,
        },
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error || `API error: ${response.status}`);
    }

    return response.json();
}

// Board functions
export async function getBoards(): Promise<any> {
    return apiRequest('/boards');
}

export async function createBoard(name: string, isPrivate: boolean, password: string | null = null): Promise<any> {
    return apiRequest('/boards', {
        method: 'POST',
        body: JSON.stringify({
            name,
            private: isPrivate,
            password
        }),
    });
}

export async function getBoardById(id: number): Promise<any> {
    return apiRequest(`/boards/id/${id}`);
}

export async function getBoardByName(name: string): Promise<any> {
    return apiRequest(`/boards/name/${name}`);
}

export async function updateBoard(id: number, updates: any): Promise<any> {
    return apiRequest(`/boards/${id}`, {
        method: 'PUT',
        body: JSON.stringify(updates),
    });
}

export async function deleteBoard(id: number): Promise<any> {
    return apiRequest(`/boards/${id}`, {
        method: 'DELETE',
    });
}

// Note functions
export async function getNotes(boardId: number): Promise<any> {
    return apiRequest(`/notes/${boardId}`);
}

export async function createNote(boardId: number, content: string, x: number, y: number): Promise<any> {
    return apiRequest('/notes', {
        method: 'POST',
        body: JSON.stringify({
            board_id: boardId,
            content,
            x,
            y
        }),
    });
}

export async function updateNote(id: number, updates: any): Promise<any> {
    return apiRequest(`/notes/${id}`, {
        method: 'PUT',
        body: JSON.stringify(updates),
    });
}

export async function deleteNote(id: number): Promise<any> {
    return apiRequest(`/notes/${id}`, {
        method: 'DELETE',
    });
}