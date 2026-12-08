from pydantic import BaseModel, Field ,EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=255)
    
    
    
    


class UserResponse(BaseModel): 
    id: int
    email: EmailStr
    username: str
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True
        from_attributes = True 
        
class UserUpdate(BaseModel): 
    email: EmailStr | None = None
    username: str | None = Field(None, min_length=3, max_length=50)
    password: str | None = Field(None, min_length=8, max_length=255)
       
    
    