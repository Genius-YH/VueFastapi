"""
Example service - business logic for example entity
Replace with your actual business logic
"""
from typing import List, Optional
from app.schemas.example import ExampleCreate, ExampleUpdate, ExampleResponse
from datetime import datetime


class ExampleService:
    """Service for handling example business logic"""
    
    # In-memory storage for demonstration
    # Replace with actual database operations
    _storage: List[dict] = []
    _id_counter: int = 1
    
    @classmethod
    def create(cls, data: ExampleCreate) -> ExampleResponse:
        """Create a new example"""
        example_dict = {
            "id": cls._id_counter,
            "name": data.name,
            "description": data.description,
            "created_at": datetime.now(),
            "updated_at": None,
        }
        cls._storage.append(example_dict)
        cls._id_counter += 1
        return ExampleResponse(**example_dict)
    
    @classmethod
    def get_by_id(cls, example_id: int) -> Optional[ExampleResponse]:
        """Get example by ID"""
        example = next(
            (item for item in cls._storage if item["id"] == example_id),
            None
        )
        if example:
            return ExampleResponse(**example)
        return None
    
    @classmethod
    def get_all(cls, skip: int = 0, limit: int = 100) -> List[ExampleResponse]:
        """Get all examples with pagination"""
        examples = cls._storage[skip:skip + limit]
        return [ExampleResponse(**item) for item in examples]
    
    @classmethod
    def update(cls, example_id: int, data: ExampleUpdate) -> Optional[ExampleResponse]:
        """Update an example"""
        example = next(
            (item for item in cls._storage if item["id"] == example_id),
            None
        )
        if not example:
            return None
        
        update_data = data.model_dump(exclude_unset=True)
        example.update(update_data)
        example["updated_at"] = datetime.now()
        
        return ExampleResponse(**example)
    
    @classmethod
    def delete(cls, example_id: int) -> bool:
        """Delete an example"""
        example = next(
            (item for item in cls._storage if item["id"] == example_id),
            None
        )
        if example:
            cls._storage.remove(example)
            return True
        return False

