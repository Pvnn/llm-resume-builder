from fastapi import APIRouter, Depends, HTTPException, status
from db import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.models import Resume, Template, User
from typing import Annotated
from services.latex_renderer import render_latex
from services.generate_pdf import compile_latex_to_pdf
from routers.llm import enhance_input
from services.auth_services import get_current_active_user
from fastapi.responses import FileResponse
import os 

router = APIRouter(prefix= "/resumes", tags=["resume"], dependencies=[Depends(get_current_active_user)])
PDF_DIR = "compiled"

@router.post("/generate-latex", status_code=status.HTTP_201_CREATED)
async def generate_latex(payload : dict, current_user : Annotated[User, Depends(get_current_active_user)], db: Session = Depends(get_db)):
  if not current_user:
    raise HTTPException(status_code=401, detail="Not authenticated")
  if not payload:
    raise HTTPException(status_code=400, detail="Payload is required")
  payload = enhance_input(payload, db)
  template_id = payload.get("template_id")
  filled_data = payload.get("data")
  if not filled_data or not template_id:
    raise HTTPException(status_code=400, detail="Missing template_id or form data!")
  template = db.get(Template, template_id)
  if not template:
      raise HTTPException(status_code=404, detail="Template not found")
  rendered_latex = render_latex(filled_data, template.latex_source)
  resume = Resume(
    user_id=current_user.id,
    template_id=template.id,
    entered_data=filled_data,
    rendered_latex=rendered_latex,
    name="untitled"
  )
  db.add(resume)
  db.commit()
  db.refresh(resume)
  return {"resume_id": resume.id}

@router.post('/compile')
async def compile_resume(data : dict,current_user : Annotated[User, Depends(get_current_active_user)], db: Session = Depends(get_db)) :
  resume = db.scalars(
    select(Resume)
    .where(Resume.id == data.get("resume_id"))
    .execution_options(populate_existing=True)
  ).first()
  if not resume or not resume.rendered_latex:
    raise HTTPException(status_code=404, detail="Resume not found or Resume latex not found")
  pdf_path = compile_latex_to_pdf(resume.rendered_latex, resume.id)
  return {"pdf_path" : pdf_path}

@router.get('/schema/{template_id}', response_model=dict)
async def get_schema(template_id: int, db: Session = Depends(get_db)):
  template = db.get(Template, template_id)
  if not template:
    raise HTTPException(status_code=404, detail="Template not found")
  return template.schema_metadata

@router.get('/{resume_id}')
def get_resume_latex(resume_id : int,current_user : Annotated[User, Depends(get_current_active_user)], db: Session= Depends(get_db)):
  if not current_user:
    return HTTPException(status_code=401, detail="Not authenticated")
  if not resume_id:
    return HTTPException(status_code=400, detail="resume_id is required")
  resume = db.get(Resume, resume_id)
  if not resume:
    return HTTPException(status_code=404, detail="Resume not found")
  if resume.user_id != current_user.id:
    raise HTTPException(status_code=403, detail="You do not have permission to access this resume")
  return resume.rendered_latex

@router.get('/pdf/{resume_id}')
def get_resume_pdf(resume_id: int,current_user: Annotated[User, Depends(get_current_active_user)], db: Session = Depends(get_db)):
    if not current_user:
      raise HTTPException(status_code=401, detail="Not authenticated")
    if not resume_id:
      raise HTTPException(status_code=400, detail="resume_id is required")
    resume = db.get(Resume, resume_id)
    if not resume:
      raise HTTPException(status_code=404, detail="Resume not found")
    if resume.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You do not have permission to access this resume")
    pdf_name = f"resume_{resume_id}.pdf"
    file_path = os.path.join(PDF_DIR, pdf_name)
    if not os.path.isfile(file_path):
      raise HTTPException(status_code=404, detail="PDF not found")
    
    return FileResponse(file_path, media_type='application/pdf', headers={"Cache-Control": "no-store"})
   
@router.get('/templates/all')
def get_all_templates(current_user : Annotated[User, Depends(get_current_active_user)], db: Session = Depends(get_db)):
  if not current_user:
    raise HTTPException(status_code=401, detail="Not authenticated")
  templates = db.scalars(select(Template)).all()
  template_data = []
  for template in templates:
    data = {'id' : template.id, 'name' : template.name, 'description': template.description, 'category': template.category, 'rating' : '5.0'}
    template_data.append(data)
  return template_data