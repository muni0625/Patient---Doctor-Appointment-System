from pydantic import BaseModel

class DepartmentRequestBody(BaseModel):
    id: int
    name: str
    description: str
    
class DepartmentResponse(BaseModel):
    id: int
    name: str
    description: str
