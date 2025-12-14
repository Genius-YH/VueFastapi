"""
Example router - CRUD operations
Replace with your actual domain routers
"""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from app.schemas.example import ExampleCreate, ExampleUpdate, ExampleResponse
from app.services.example_service import ExampleService

router = APIRouter()


@router.post("", response_model=ExampleResponse, status_code=status.HTTP_201_CREATED)
async def create_example(data: ExampleCreate):
    """Create a new example"""
    return ExampleService.create(data)


@router.get("", response_model=List[ExampleResponse])
async def get_examples(skip: int = 0, limit: int = 100):
    """Get all examples with pagination"""
    return ExampleService.get_all(skip=skip, limit=limit)


@router.get("/{example_id}", response_model=ExampleResponse)
async def get_example(example_id: int):
    """Get example by ID"""
    example = ExampleService.get_by_id(example_id)
    if not example:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Example with id {example_id} not found"
        )
    return example


@router.put("/{example_id}", response_model=ExampleResponse)
async def update_example(example_id: int, data: ExampleUpdate):
    """Update an example"""
    example = ExampleService.update(example_id, data)
    if not example:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Example with id {example_id} not found"
        )
    return example


@router.delete("/{example_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_example(example_id: int):
    """Delete an example"""
    success = ExampleService.delete(example_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Example with id {example_id} not found"
        )
    return None

