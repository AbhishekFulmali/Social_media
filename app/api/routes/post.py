
from fastapi import APIRouter, Depends,UploadFile, File, Form, HTTPException, status
from sqlalchemy.orm import Session
from app.models.user import UserModel
from app.core.database import get_db
from app.schemas.post import  PostResponseSchema, PostUpdateSchema
from app.services.post_service import PostService
from app.core.roles import require_user

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/", response_model=PostResponseSchema)
def create_post(
    content: str = Form(...),
    image: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return PostService.create_post(
        db=db,
        user_id=current_user.id,
        content=content,
        image=image
    )
@router.get("/feed", response_model=list[PostResponseSchema])
def get_feed(
    db: Session = Depends(get_db)
):
    return PostService.get_feed(db)


@router.get("/user/{user_id}", response_model=list[PostResponseSchema])
def get_user_posts(
    user_id: int,
    db: Session = Depends(get_db)
):
    return PostService.get_user_posts(db, user_id)

# ✅ UPDATE POST
@router.put("/update/{post_id}", response_model=PostResponseSchema)
def update_post_content(
    post_id: int,
    payload: PostUpdateSchema,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    post = PostService.get_post_by_id(db, post_id)

    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to edit this post"
        )

    return PostService.update_post_content(
        db=db,
        post_id=post_id,
        new_content=payload.content
    )

@router.delete("/delete/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    post = PostService.get_post_by_id(db, post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to delete this post"
        )

    PostService.delete_post(db, post_id)
    return {"detail": "Post deleted successfully"}




@router.put("/update-image/{post_id}", response_model=PostResponseSchema)
def update_post_image(
    post_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return PostService.update_post_image(
        db=db,
        post_id=post_id,
        current_user_id=current_user.id,
        image=image
    )