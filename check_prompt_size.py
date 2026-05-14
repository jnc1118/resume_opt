import sys
import os

# Add the project root to sys.path
sys.path.append("c:/smart_resume")

from core.schemas import BackendPayload, ParsedResume, ParsedJobDescription, TemplateType
from core.prompt_builder import build_phase2_prompt

pr = ParsedResume(
    raw_text='Raw text here', 
    name='Anas', 
    email='', 
    phone='', 
    location='', 
    summary='', 
    skills=['python', 'java', 'react'], 
    experience=[], 
    projects=[], 
    education=[], 
    certifications=[]
)
pjd = ParsedJobDescription(
    raw_text='JD here', 
    target_role='Software Engineer', 
    detected_domain='Backend', 
    required_skills=['python'], 
    preferred_skills=[], 
    required_experience_years=0, 
    key_responsibilities=[]
)
payload = BackendPayload(
    session_id='123', 
    parsed_resume=pr, 
    parsed_jd=pjd, 
    semantic_similarity_score=50, 
    selected_template=TemplateType.FRESHER_ACADEMIC
)

prompt = build_phase2_prompt(payload)
print(f"Prompt length in chars: {len(prompt)}")
print(f"Approx tokens: {len(prompt) // 4}")
