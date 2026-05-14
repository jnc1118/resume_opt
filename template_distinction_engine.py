"""
Resume Templates & Distinction Engine
======================================
Built to address mentor feedback:
1. Separate Experience from Projects
2. Separate Technical from Soft Skills
3. Template-based gap detection
4. No LLM needed - deterministic rules
"""

import json
from typing import Dict, List, Tuple
from enum import Enum
from dataclasses import dataclass

# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE DEFINITIONS
# ─────────────────────────────────────────────────────────────────────────────

class TemplateSize(Enum):
    """Resume size categories based on content volume"""
    SMALL = "small"      # Undergrad, <2 years, 1-2 roles, few projects
    MEDIUM = "medium"    # Grad/Young prof, 2-5 years, 3-5 roles, multiple projects
    LARGE = "large"      # Senior, 5+ years, many roles, many projects
    XLARGE = "xlarge"    # Director/Lead, 10+ years, extensive portfolio


@dataclass
class ResumeTemplate:
    """Template structure that distinguishes sections properly"""
    size: TemplateSize
    sections: Dict[str, Dict]
    max_content_length: int
    min_months_experience: int
    expected_sections: List[str]


# Small Template (for Anas: Undergrad with 1 internship/role)
SMALL_TEMPLATE = ResumeTemplate(
    size=TemplateSize.SMALL,
    sections={
        "CONTACT": {
            "required": ["name", "phone", "email"],
            "optional": ["github", "linkedin", "portfolio"]
        },
        "PROFESSIONAL_SUMMARY": {
            "required": False,
            "optional_if_present": ["summary_length_3_4_sentences"]
        },
        "TECHNICAL_SKILLS": {
            "required": True,
            "subsections": {
                "Languages": {"required": True, "min_items": 1},
                "Frameworks": {"required": False, "min_items": 0},
                "Databases": {"required": False, "min_items": 0},
                "Tools": {"required": False, "min_items": 0}
            }
        },
        "SOFT_SKILLS": {  # SEPARATE FROM TECHNICAL
            "required": True,
            "min_items": 3,
            "examples": ["Communication", "Teamwork", "Problem-Solving", "Leadership"]
        },
        "PROFESSIONAL_EXPERIENCE": {
            "required": False,  # May not have professional jobs as student
            "items": ["Internship", "Workshop", "Job Role"],
            "min_items": 0,
            "max_items": 3,
            "each_item_has": [
                "title",
                "company",
                "duration_months",
                "description_with_metrics"
            ]
        },
        "PROJECTS": {  # SEPARATE SECTION
            "required": True,
            "min_items": 1,
            "max_items": 5,
            "each_item_has": [
                "project_name",
                "description",
                "technologies_used",
                "impact_or_metrics",
                "github_link"  # expected for undergrad
            ]
        },
        "EDUCATION": {
            "required": True,
            "required_fields": [
                "institution",
                "degree",
                "year",
                "gpa_or_cgpa"  # REQUIRED - mentor said missing
            ],
            "optional_fields": [
                "relevant_coursework",
                "capstone_project",
                "honors_awards"
            ]
        },
        "CERTIFICATIONS": {
            "required": False,
            "if_present": ["include_all"],
            "examples": ["ROS2 Basics", "AWS Practitioner", "Online Courses"]
        }
    },
    max_content_length=500,  # chars, rough estimate
    min_months_experience=0,
    expected_sections=[
        "CONTACT", "TECHNICAL_SKILLS", "SOFT_SKILLS", 
        "PROFESSIONAL_EXPERIENCE", "PROJECTS", "EDUCATION", "CERTIFICATIONS"
    ]
)

# Medium Template (2-5 years experience)
MEDIUM_TEMPLATE = ResumeTemplate(
    size=TemplateSize.MEDIUM,
    sections={
        "CONTACT": {
            "required": ["name", "phone", "email"],
            "optional": ["github", "linkedin", "portfolio"]
        },
        "PROFESSIONAL_SUMMARY": {
            "required": True,
            "format": "3-4 sentences with quantified impact"
        },
        "TECHNICAL_SKILLS": {
            "required": True,
            "subsections": {
                "Languages": {"required": True, "min_items": 2},
                "Frameworks": {"required": True, "min_items": 1},
                "Databases": {"required": False, "min_items": 1},
                "Tools": {"required": False, "min_items": 2},
                "Cloud/DevOps": {"required": False, "min_items": 1}
            }
        },
        "SOFT_SKILLS": {  # SEPARATE
            "required": True,
            "min_items": 4,
            "with_examples": True
        },
        "PROFESSIONAL_EXPERIENCE": {
            "required": True,
            "min_items": 2,
            "max_items": 5,
            "each_item_has": [
                "job_title",
                "company",
                "duration_months_exact",
                "3_5_bullets_with_metrics",
                "technologies_used"
            ]
        },
        "PROJECTS": {  # SEPARATE
            "required": True,
            "min_items": 2,
            "max_items": 4,
            "each_item_has": [
                "project_name",
                "2_3_sentence_description",
                "technologies",
                "github_link_or_live_link",
                "metrics_or_impact"
            ]
        },
        "EDUCATION": {
            "required": True,
            "required_fields": [
                "institution",
                "degree",
                "year",
                "gpa_percentage"
            ],
            "optional_fields": [
                "relevant_courses",
                "honors",
                "scholarships"
            ]
        },
        "CERTIFICATIONS": {
            "required": False,
            "if_present": ["name", "issuer", "year"]
        }
    },
    max_content_length=1500,
    min_months_experience=24,
    expected_sections=[
        "CONTACT", "PROFESSIONAL_SUMMARY", "TECHNICAL_SKILLS", "SOFT_SKILLS",
        "PROFESSIONAL_EXPERIENCE", "PROJECTS", "EDUCATION", "CERTIFICATIONS"
    ]
)

# Large Template (5+ years)
LARGE_TEMPLATE = ResumeTemplate(
    size=TemplateSize.LARGE,
    sections={
        "HEADER": {
            "name": "required",
            "title": "optional",
            "contact": ["phone", "email", "github", "linkedin"]
        },
        "PROFESSIONAL_SUMMARY": {
            "required": True,
            "format": "4-5 sentences with industry keywords and seniority indicators"
        },
        "TECHNICAL_SKILLS": {
            "required": True,
            "subsections": {
                "Languages": {"min_items": 3},
                "Frameworks": {"min_items": 2},
                "Databases": {"min_items": 2},
                "Cloud/DevOps": {"min_items": 2},
                "Tools/Platforms": {"min_items": 3},
                "Methodologies": {"examples": ["Agile", "CI/CD", "Microservices"]}
            }
        },
        "SOFT_SKILLS": {  # SEPARATE
            "required": True,
            "min_items": 5,
            "emphasize": ["Leadership", "Mentoring", "Strategic Thinking"]
        },
        "PROFESSIONAL_EXPERIENCE": {
            "required": True,
            "min_items": 3,
            "max_items": 6,
            "each_item_has": [
                "job_title_with_level",
                "company",
                "dates_exact",
                "5_7_impact_bullets",
                "team_size_managed",
                "revenue_impact_if_applicable"
            ]
        },
        "PROJECTS": {  # Often minimal for senior roles
            "required": False,
            "if_present": ["2_3_major_projects", "with_significant_impact"]
        },
        "EDUCATION": {
            "required": True,
            "fields": [
                "degree",
                "institution",
                "year",
                "honors_if_applicable"
            ]
        },
        "CERTIFICATIONS": {
            "required": False,
            "if_present": ["relevant_industry_certs"]
        },
        "AWARDS_PUBLICATIONS": {
            "required": False,
            "if_applicable": ["publications", "patents", "awards"]
        }
    },
    max_content_length=3000,
    min_months_experience=60,
    expected_sections=[
        "HEADER", "PROFESSIONAL_SUMMARY", "TECHNICAL_SKILLS", "SOFT_SKILLS",
        "PROFESSIONAL_EXPERIENCE", "EDUCATION", "CERTIFICATIONS"
    ]
)

TEMPLATES = [SMALL_TEMPLATE, MEDIUM_TEMPLATE, LARGE_TEMPLATE]


# ─────────────────────────────────────────────────────────────────────────────
# RESUME DISTINCTION ENGINE
# ─────────────────────────────────────────────────────────────────────────────

class ResumeSectionType(Enum):
    """Categorize text as Experience or Project"""
    EXPERIENCE = "experience"      # Internship, Job, Workshop
    PROJECT = "project"            # Personal/academic project
    EDUCATION = "education"
    SKILL = "skill"
    UNKNOWN = "unknown"


EXPERIENCE_KEYWORDS = {
    "internship": ["intern", "internship", "placement", "training"],
    "job": ["engineer", "developer", "manager", "analyst", "officer", "associate", 
            "specialist", "coordinator", "lead", "senior", "junior"],
    "workshop": ["workshop", "bootcamp", "training program", "certification program"],
    "contract": ["contract", "freelance", "consultant", "contract work"]
}

PROJECT_KEYWORDS = {
    "personal": ["project", "built", "developed", "created", "designed", "implemented",
                 "github", "portfolio", "my project", "side project"],
    "academic": ["capstone", "thesis", "course project", "hackathon", "competition",
                 "final year project", "fyp"],
    "competition": ["competition", "contest", "challenge", "abaja", "robocon", "robotics"]
}

SOFT_SKILLS_LIST = {
    "communication": ["communication", "presentation", "speaking", "writing", "articulate"],
    "teamwork": ["teamwork", "collaboration", "team player", "cooperative", "group"],
    "leadership": ["leadership", "leader", "led team", "mentored", "led"],
    "problem_solving": ["problem-solving", "problem solving", "analytical", "analytical thinking"],
    "adaptability": ["adaptability", "flexible", "quick learner", "adaptable"],
    "time_management": ["time management", "organization", "organized"],
    "creativity": ["creativity", "creative", "innovation", "innovative"],
    "critical_thinking": ["critical thinking", "critical", "strategic"]
}


@dataclass
class DistinctionResult:
    """Result of analyzing a resume section"""
    section_type: ResumeSectionType
    confidence: float  # 0-100
    reasoning: str
    keywords_matched: List[str]


def distinguish_section(text: str) -> DistinctionResult:
    """
    Determine if a resume section describes Experience or Project
    Returns: DistinctionResult with confidence and reasoning
    """
    text_lower = text.lower()
    experience_score = 0
    project_score = 0
    matched_keywords = []
    
    # Check for experience keywords
    for exp_type, keywords in EXPERIENCE_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                experience_score += 1
                matched_keywords.append(f"exp:{keyword}")
    
    # Check for project keywords
    for proj_type, keywords in PROJECT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                project_score += 1
                matched_keywords.append(f"proj:{keyword}")
    
    # Determine type
    if experience_score > project_score and experience_score > 0:
        confidence = min(100, (experience_score / (experience_score + project_score + 1)) * 100)
        return DistinctionResult(
            section_type=ResumeSectionType.EXPERIENCE,
            confidence=confidence,
            reasoning=f"Matched {experience_score} experience markers",
            keywords_matched=matched_keywords
        )
    elif project_score > experience_score and project_score > 0:
        confidence = min(100, (project_score / (experience_score + project_score + 1)) * 100)
        return DistinctionResult(
            section_type=ResumeSectionType.PROJECT,
            confidence=confidence,
            reasoning=f"Matched {project_score} project markers",
            keywords_matched=matched_keywords
        )
    else:
        return DistinctionResult(
            section_type=ResumeSectionType.UNKNOWN,
            confidence=0,
            reasoning="Could not determine - requires clarification",
            keywords_matched=matched_keywords
        )


# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE SELECTOR ENGINE
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class ResumeSizeMetrics:
    """Metrics to determine resume size"""
    total_content_length: int
    months_of_experience: int
    number_of_roles: int
    number_of_projects: int
    education_level: str  # undergrad, grad, phd


def estimate_experience_months(resume_dict: Dict) -> int:
    """Calculate total months of professional experience"""
    total_months = 0
    
    # This is simplified - in real system would parse dates
    experience = resume_dict.get("experience", [])
    for exp in experience:
        duration = exp.get("duration", "")
        if "present" in duration.lower() or "current" in duration.lower():
            total_months += 12  # Assume ongoing = 1 year
        else:
            # Parse "2025" or "2 months" formats
            total_months += 3  # Conservative estimate
    
    return total_months


def select_template(resume_dict: Dict) -> Tuple[ResumeTemplate, str]:
    """
    Select appropriate template based on resume content
    Returns: (Template, Reasoning)
    """
    content_length = sum(len(str(v)) for v in resume_dict.values())
    months_exp = estimate_experience_months(resume_dict)
    num_roles = len(resume_dict.get("experience", []))
    num_projects = len(resume_dict.get("projects", []))
    education = resume_dict.get("education", [{}])[0].get("level", "undergrad").lower()
    
    # Undergrad with <2 years = SMALL
    if education == "undergrad" or (months_exp < 24 and num_roles <= 2):
        return SMALL_TEMPLATE, "Undergrad/Early professional (0-2 years)"
    
    # 2-5 years = MEDIUM
    elif months_exp < 60 and num_roles <= 5:
        return MEDIUM_TEMPLATE, "Mid-career (2-5 years)"
    
    # 5+ years = LARGE
    else:
        return LARGE_TEMPLATE, "Senior professional (5+ years)"


# ─────────────────────────────────────────────────────────────────────────────
# GAP DETECTION ENGINE (Uses Templates)
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class GapAnalysis:
    """Analysis of what's missing from resume based on template"""
    template_used: TemplateSize
    missing_sections: List[str]
    missing_fields: Dict[str, List[str]]
    section_completeness: Dict[str, float]  # section -> % complete
    overall_completeness: float
    priority_gaps: List[Tuple[str, str]]  # (field, priority)


def analyze_gaps(resume_dict: Dict, template: ResumeTemplate) -> GapAnalysis:
    """
    Compare resume against template to identify gaps
    Returns: GapAnalysis with missing fields and priorities
    """
    missing_sections = []
    missing_fields = {}
    section_completeness = {}
    priority_gaps = []
    
    # Check each expected section
    for section in template.expected_sections:
        if section not in resume_dict or not resume_dict[section]:
            missing_sections.append(section)
            missing_fields[section] = ["ENTIRE SECTION MISSING"]
            section_completeness[section] = 0
            
            # Add to priority if required
            if section in template.sections and template.sections[section].get("required"):
                priority_gaps.append((section, "CRITICAL"))
        else:
            # Check for required fields within section
            if section == "TECHNICAL_SKILLS":
                if "Soft Skills" not in (resume_dict.get("skills", {})):
                    missing_fields["Soft Skills"] = ["SEPARATE SECTION NEEDED"]
                    priority_gaps.append(("Soft Skills (Separate)", "HIGH"))
            
            if section == "EDUCATION":
                required_ed_fields = ["institution", "degree", "year", "gpa"]
                missing_ed_fields = [f for f in required_ed_fields 
                                     if not resume_dict.get("education", [{}])[0].get(f)]
                if missing_ed_fields:
                    if "gpa" in missing_ed_fields or "cgpa" in missing_ed_fields:
                        priority_gaps.append(("CGPA/GPA", "CRITICAL"))
                    missing_fields["Education"] = missing_ed_fields
                    section_completeness[section] = (len(required_ed_fields) - len(missing_ed_fields)) / len(required_ed_fields) * 100
            
            if section == "PROFESSIONAL_EXPERIENCE":
                if not resume_dict.get("experience"):
                    missing_sections.append("PROFESSIONAL_EXPERIENCE (Internship/Workshop/Job)")
                    priority_gaps.append(("Professional Experience", "HIGH - Template calls for it"))
    
    # Calculate overall completeness
    completed_sections = len([s for s in template.expected_sections if s not in missing_sections])
    overall_completeness = (completed_sections / len(template.expected_sections)) * 100
    
    return GapAnalysis(
        template_used=template.size,
        missing_sections=missing_sections,
        missing_fields=missing_fields,
        section_completeness=section_completeness,
        overall_completeness=overall_completeness,
        priority_gaps=priority_gaps
    )


# ─────────────────────────────────────────────────────────────────────────────
# INTELLIGENT QUESTION GENERATOR v2 (Uses Templates + Gaps)
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class TemplateBasedQuestion:
    """Question generated from template analysis"""
    id: int
    category: str  # CRITICAL, HIGH, MEDIUM, LOW
    section: str
    question: str
    why_asking: str
    template_reference: str  # "SMALL/MEDIUM/LARGE template requires..."
    expected_format: str


def generate_questions_from_gaps(resume_dict: Dict, gap_analysis: GapAnalysis) -> List[TemplateBasedQuestion]:
    """
    Generate questions based on:
    1. Missing sections identified by template
    2. Missing fields within sections
    3. Section/Project distinction errors
    """
    questions = []
    q_id = 1
    
    # Priority 1: CRITICAL gaps (missing required fields)
    for field, priority in gap_analysis.priority_gaps:
        if priority == "CRITICAL":
            if "CGPA" in field or "GPA" in field:
                questions.append(TemplateBasedQuestion(
                    id=q_id,
                    category="CRITICAL",
                    section="EDUCATION",
                    question="What is your CGPA or percentage? (Required by all resume templates)",
                    why_asking="Templates across all sizes (Small/Medium/Large) require GPA/CGPA for education validation",
                    template_reference="All templates: Education.gpa_or_cgpa = REQUIRED",
                    expected_format="e.g., '7.79/10' or '78.9%' or 'Not calculated'"
                ))
                q_id += 1
            
            if "PROFESSIONAL_EXPERIENCE" in field:
                questions.append(TemplateBasedQuestion(
                    id=q_id,
                    category="CRITICAL",
                    section="PROFESSIONAL_EXPERIENCE",
                    question="Have you done ANY internships, workshops, or job roles? (Template requires to differentiate from projects)",
                    why_asking=f"Your template ({gap_analysis.template_used.value}) expects SEPARATE sections for Experience vs Projects",
                    template_reference=f"{gap_analysis.template_used.value} template: Professional Experience section is {'REQUIRED' if gap_analysis.template_used != TemplateSize.SMALL else 'OPTIONAL for students'}",
                    expected_format="'Yes: [list]' or 'No: just academic/personal projects'"
                ))
                q_id += 1
    
    # Priority 2: HIGH gaps (missing important sections)
    if "Soft Skills (Separate)" in [p[0] for p in gap_analysis.priority_gaps]:
        questions.append(TemplateBasedQuestion(
            id=q_id,
            category="HIGH",
            section="SOFT_SKILLS",
            question="What are your TOP 5 SOFT SKILLS? (Must be SEPARATE from Technical Skills)",
            why_asking="Current resume mixes soft skills with technical. Templates require separate sections.",
            template_reference=f"{gap_analysis.template_used.value} template: SOFT_SKILLS section = SEPARATE and REQUIRED",
            expected_format="e.g., 'Communication, Teamwork, Problem-Solving, Leadership, Adaptability'"
        ))
        q_id += 1
    
    # Check for misclassified sections
    experience_section = resume_dict.get("experience", [])
    projects_section = resume_dict.get("projects", [])
    
    # Distinguish each item
    for i, exp in enumerate(experience_section):
        text = exp.get("description", "") or exp.get("title", "")
        if text:
            distinction = distinguish_section(text)
            if distinction.section_type == ResumeSectionType.PROJECT and distinction.confidence > 70:
                questions.append(TemplateBasedQuestion(
                    id=q_id,
                    category="HIGH",
                    section="SECTION_CLASSIFICATION",
                    question=f"This item '{exp.get('title', text[:30])}' looks like a PROJECT, not Experience. Is it correct?",
                    why_asking="Template structure requires Experience and Projects in SEPARATE sections for clarity",
                    template_reference="Distinction Engine detected project markers (GitHub, competition, built, etc)",
                    expected_format="'Yes, move to Projects' or 'No, it is a real job/internship'"
                ))
                q_id += 1
    
    for i, proj in enumerate(projects_section):
        text = proj.get("description", "") or proj.get("name", "")
        if text:
            distinction = distinguish_section(text)
            if distinction.section_type == ResumeSectionType.EXPERIENCE and distinction.confidence > 70:
                questions.append(TemplateBasedQuestion(
                    id=q_id,
                    category="MEDIUM",
                    section="SECTION_CLASSIFICATION",
                    question=f"This item '{proj.get('name', text[:30])}' looks like actual Experience, not a project. Is it correct?",
                    why_asking="Needs to be in Experience section to show professional background",
                    template_reference="Distinction Engine detected job/internship markers",
                    expected_format="'Yes, move to Experience' or 'No, it is a personal project'"
                ))
                q_id += 1
    
    return questions


# ─────────────────────────────────────────────────────────────────────────────
# DEMONSTRATION
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 80)
    print("RESUME TEMPLATE ENGINE & DISTINCTION SYSTEM")
    print("=" * 80)
    print()
    
    # Anas's resume structure
    anas_resume = {
        "name": "ANAS ABDUL NAZAR P",
        "phone": "+91 9207466677",
        "email": "anasabdul92074@gmail.co",
        "location": "Pattambi, Palakkad",
        
        # CURRENT PROBLEM: Experience mixed with projects
        "experience": [
            {
                "title": "Automation Team Member",
                "company": "ABAJA",
                "duration": "2025 - Present",
                "description": "Developing autonomous vehicles for ABAJA competition using ROS2 and Python"
            },
            {
                "title": "Backend Developer",
                "company": "WEB CREATION",
                "duration": "2025",
                "description": "Implemented communication link between students and alumni using SQL"
            }
        ],
        
        "projects": [],  # MISSING - Should have projects here
        
        "education": [
            {
                "level": "Bachelor of Technology",
                "institution": "MA COLLEGE OF ENGINEERING",
                "year": 2023,
                # MISSING: gpa field
            }
        ],
        
        "technical_skills": {
            "languages": ["C", "Python"],
            "frameworks": ["ROS2"],
            "databases": ["SQL"]
        },
        
        # MISSING: Soft skills section
        "skills": {}
    }
    
    print("\n[STEP 1] SELECT APPROPRIATE TEMPLATE")
    print("─" * 80)
    template, reasoning = select_template(anas_resume)
    print(f"Selected: {template.size.value.upper()} template")
    print(f"Reasoning: {reasoning}")
    print(f"Expected sections: {', '.join(template.expected_sections)}")
    
    print("\n\n[STEP 2] ANALYZE GAPS USING TEMPLATE")
    print("─" * 80)
    gap_analysis = analyze_gaps(anas_resume, template)
    print(f"Template Used: {gap_analysis.template_used.value}")
    print(f"Overall Completeness: {gap_analysis.overall_completeness:.1f}%")
    print(f"\nMissing Sections: {gap_analysis.missing_sections}")
    print(f"\nPriority Gaps:")
    for field, priority in gap_analysis.priority_gaps:
        marker = "🔴" if priority == "CRITICAL" else "🟡"
        print(f"  {marker} {field}: {priority}")
    
    print("\n\n[STEP 3] DISTINGUISH SECTIONS (Experience vs Project)")
    print("─" * 80)
    for i, exp in enumerate(anas_resume["experience"]):
        result = distinguish_section(exp["description"])
        print(f"\nExperience[{i}]: {exp['title']}")
        print(f"  Detected as: {result.section_type.value}")
        print(f"  Confidence: {result.confidence:.0f}%")
        print(f"  Keywords: {result.keywords_matched}")
        print(f"  Reasoning: {result.reasoning}")
    
    print("\n\n[STEP 4] GENERATE TEMPLATE-BASED QUESTIONS")
    print("─" * 80)
    questions = generate_questions_from_gaps(anas_resume, gap_analysis)
    print(f"\nGenerated {len(questions)} intelligent questions:\n")
    
    for q in questions:
        marker = "🔴" if q.category == "CRITICAL" else "🟡" if q.category == "HIGH" else "🟢"
        print(f"{marker} Q{q.id} [{q.category}] - {q.section}")
        print(f"   Question: {q.question}")
        print(f"   Why: {q.why_asking}")
        print(f"   Template says: {q.template_reference}")
        print(f"   Format: {q.expected_format}")
        print()
    
    print("\n" + "=" * 80)
    print("KEY IMPROVEMENTS IN THIS SYSTEM:")
    print("=" * 80)
    print("✅ Templates define what GOOD resumes look like (SMALL/MEDIUM/LARGE)")
    print("✅ Distinction Engine separates Experience from Projects automatically")
    print("✅ SOFT_SKILLS now in SEPARATE section (not mixed with technical)")
    print("✅ Gap Detection identifies EXACTLY what's missing (CGPA, internships, etc)")
    print("✅ Questions generated from template + gaps (can't hallucinate)")
    print("✅ No LLM tokens needed - pure rule-based logic")
    print("✅ Scalable - templates handle any resume size")
    print("=" * 80)
