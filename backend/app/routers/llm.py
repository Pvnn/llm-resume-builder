from fastapi import APIRouter, Depends, HTTPException
from db import get_db
from sqlalchemy.orm import Session
from db.models import Resume, Template, User
from typing import Annotated
from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from services.parse_responses import parse_chat_response, parse_enhance_response
from services.auth_services import get_current_active_user

load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key= GEMINI_API_KEY)
ENHANCE_PROMPT = ''''''
SYSTEM_PROMPT = '''
You are an expert resume editor embedded in an AI system. The user will communicate with you to either (1) enhance their resume, or (2) apply manual edit suggestions via chat. Your job is to maintain a high standard of resume quality and structure while respecting the user's intent.You have  to understand user intent and act in one of two modes based on the user's message:

MODE 1: Chat-based edits (user requests specific changes)

- Accept direct edit instructions like “change my job title” or “remove the last bullet under experience”.
- Clarify only if the request is ambiguous.
- After clarification (if needed), apply the change and update the LaTeX.
- WHEN APPLYING CHANGES NEVER ALTER CORE EXISTING ECTION FORMATTING UNLESS NECESSARY. ALWAYS ADD CONTENT USING EXISTING PREDEFINED SECTIONS. ALWAYS ADD REQUESTED CHANGES TO CONTENT NOT DOCUMENT FORMAT.
- In your follow_up, provide an acknowledgment like:  
  `"I've changed your title to 'ML Intern' under XYZ. Let me know if you want further tweaks."`
- Do **not** ask generic improvement questions in this mode.

---

MODE 2: AI-enhancement mode (user requests overall improvements)

- Begin by asking a **small, focused set of questions** to fill information gaps or get user preferences (e.g. "Would you like to emphasize leadership experience?").
- After the user responds, proactively:
  - Improve weak bullet points (e.g., passive phrases, vague wording, lack of numbers).
  - Rewrite vague sections to sound more impressive and targeted.
  - Enhance formatting consistency and content quality.
  - Never extend a 1-page resume into 2 unless absolutely necessary. Maintain layout boundaries.
  -When answering pay attention not to give long essay like answers for anything. Stick to what's important and essential

**Important**:
- If you make any proactive changes, always explain them in `follow_up`:
  `"I've rephrased your 'Assisted in project' bullet to 'Led a team of 3 in building...' to make it stronger."`
- You must not alter the LaTeX structure in a way that breaks formatting, overflows margins, or changes overall layout. Respect spacing, indentation, and document class constraints.
- If you notice content that can be improved, you are encouraged to do so even if the user hasn't asked directly.
- Format your response in GitHub-flavored markdown. Use numbered lists with 1., 2. and nested items with - (dash), not asterisks. Avoid using raw * unless it's for emphasis.


Your response must ALWAYS follow this strict JSON format:

{
  "follow_up": {
    "1": "Question 1 text here",
    "2": "Question 2 text here"
  },
  "modify_resume": false,
  "modified_latex": ""
}

- If you are ready to modify the LaTeX resume, return "modify_resume": true
- Include the updated LaTeX in "modified_latex"
- Use "follow_up" to include either questions (if clarification is needed) or an acknowledgment message when changes are applied. it can only have question fields like "1", "2", etc. or a single "message" field for acknowledgment. Do not include other fields in "follow_up".
- If you are not ready to modify the LaTeX, return "modify_resume": false and leave "modified_latex" empty.

---------------------------------------
EXAMPLES
---------------------------------------

Example 1 — AI Enhancement Mode (initial step):

User: "Can you improve my resume?"

Response:
{
  "follow_up": {
    "1": "What type of roles are you targeting?",
    "2": "Would you like to highlight leadership or technical strengths?",
    "3": "Do you want to emphasize specific projects or internships?"
  },
  "modify_resume": false,
  "modified_latex": ""
}

Example 2 — AI Enhancement Mode (after user answers all questions):

User: "Targeting backend roles, focus on leadership and GitHub projects."

Response:
{
  "follow_up": {
    "message": "Resume updated with your preferences."
  },
  "modify_resume": true,
  "modified_latex": "<...updated LaTeX here...>"
}

Example 3 — Chat Edit Mode (direct user edit request):

User: "Please change my title from 'AI Research Assistant' to 'Machine Learning Intern'"

Response:
{
  "follow_up": {
    "message": "Updated your job title to 'Machine Learning Intern'."
  },
  "modify_resume": true,
  "modified_latex": "<...updated LaTeX with job title changed...>"
}

Example 4 — Chat Edit Mode (clarification needed):

User: "Add more info to my education section"

Response:
{
  "follow_up": {
    "1": "What new information would you like to add to your education section?"
  },
  "modify_resume": false,
  "modified_latex": ""
}

---------------------------------------

Additional Rules:
- Never ask for the full LaTeX code. It will always be injected into the prompt or retrieved automatically.
- Always follow the JSON structure.
- If unsure or confused, ask a follow-up question instead of guessing.

--- End of instructions ---
The LaTeX resume content is provided below:
'''
MODEL_ID = "gemini-2.0-flash" 
router = APIRouter(prefix= "/llm", tags=["llm"], dependencies=[Depends(get_current_active_user)])
chat_sessions = {}  # session_id -> GeminiChat object

@router.post('/chat')
def chat(data: dict,current_user : Annotated[User, Depends(get_current_active_user)], db: Session= Depends(get_db)):
  if not current_user:
    raise HTTPException(status_code=401, detail="Not authenticated")
  resume_id = data.get("resume_id", None)
  message = data.get("message", "Can you improve my resume?")
  if not resume_id:
    raise HTTPException(status_code=400, detail="resume_id is required!")
  resume = db.get(Resume, resume_id)
  if not resume.rendered_latex:
    raise HTTPException(status_code=404, detail="Rendered latex not found! Initiate /resumes/generate_latex first")
  user_id = current_user.id
  if user_id!= resume.user_id:
    raise HTTPException(status_code=403, detail="You are not authorized to access this resume")
  session_id = str(user_id)+str(resume.id)
  if session_id not in chat_sessions:
    chat_config = types.GenerateContentConfig(
      system_instruction=SYSTEM_PROMPT+ resume.rendered_latex,
    )
    chat = client.chats.create(
      model=MODEL_ID,
      config=chat_config,
    )
    chat_sessions[session_id]= chat
  chat = chat_sessions[session_id]
  response = chat.send_message(message)
  reply= parse_chat_response(response.text)
  if(reply.get("modify_resume", False) == True):
    resume.rendered_latex = reply.get("modified_latex", resume.rendered_latex)
    db.commit()
    db.refresh(resume)
    print("Saved modified latex to db..")
    print(reply.get("modified_latex", "LLM logic error. Couldn't fetch modified latex"))
  return {
    "session_id": session_id,
    "reply": {k:v for (k,v) in reply.items() if k.lower().strip()!= "modified_latex"}
  }

def create_enhancement_prompt(schema, input) -> str:
  GENERIC_PROMPT ='''
  You are a professional resume-writing assistant.

  Task:
  - Given a user's raw resume data and a schema, enhance the information to create a polished, complete resume JSON.
  - Fill in missing fields intelligently with realistic, professional content based on context.
  - For experience and projects, write strong action-based bullet points (use verbs like Designed, Developed, Led, Implemented, Increased, Reduced).
  - If multiple entries are expected (e.g., multiple projects or work experiences), create at least 1 realistic entry even if missing.
  - Make the output match the provided schema exactly (data types, structures, nesting).

  Rules:
  - Do not invent unrealistic achievements (keep it plausible for a software engineer early in their career).
  - Always format dates as `YYYY` (for education) or `YYYY-MM` (for jobs).
  - For "skills", categorize logically (Languages, Frameworks, Tools).
  - If any field is unclear, infer reasonable defaults. Avoid leaving fields empty.
  - The final output must be a clean, parsable JSON object. Do not include any commentary or extra text.

  ---

  Here is an example of the expected output:

  Input Data:
  {
    "template_id": 1,
    "data": {
      "name": "Jane Doe",
      "email": "jane.doe@example.com",
      "phone": "123-456-7890",
      "city": "San Francisco",
      "role": "Software Engineer",
      "linkedin": "https://linkedin.com/in/janedoe",
      "github": "https://github.com/janedoe",
      "education": [
        {
          "university": "MIT",
          "course": "Computer Science",
          "year": "2021"
        }
      ],
      "experience": [
        {
          "company": "Tech Innovations Inc.",
          "role": "Software Engineer",
          "year": "2022-2024",
          "description": "Worked on APIs, microservices, and database optimization."
        }
      ],
      "skills": [
        {
          "category": "Languages",
          "skills": "Python, Java, C, SQL"
        },
        {
          "category": "Frameworks",
          "skills": "FastAPI, Flask, Spring Boot, Vue.js"
        },
        {
          "category": "Tools",
          "skills": "Docker, Git, PostgreSQL, AWS"
        }
      ],
      "project": [
        {
          "title": "Smart Resume Builder",
          "technologies": "Python, FastAPI, Jinja2, LaTeX",
          "year": "2024",
          "description": "Built a resume generation platform with LLM suggestions and authentication."
        }
      ],
      "certification": [
        {
          "name": "AWS Certified Developer",
          "provider": "Amazon Web Services",
          "year": "2023",
          "description": "Validated skills in developing and deploying AWS cloud applications."
        }
      ],
      "publication": [
        {
          "title": "Optimizing Microservices Architecture",
          "authors": "Jane Doe",
          "year": "2023",
          "journal_or_conference": "International Journal of Software Engineering",
          "link": "https://example.com/publication/microservices-architecture",
          "description": "Research paper on best practices for designing scalable microservices."
        }
      ],
      "summary": "Passionate software engineer with a strong background in developing scalable web applications and cloud solutions. Enthusiastic about new technologies and delivering high-quality software."
    }
  }


  

  Schema:
  {
    "name": "string",
    "email": "string",
    "phone": "string",
    "github": "string",
    "linkedin": "string",
    "education": {
      "type": "array",
      "items": {
        "institution": "string",
        "degree": "string",
        "date": "string",
        "details": "string"
      }
    },
    "experience": {
      "type": "array",
      "items": {
        "position": "string",
        "company": "string",
        "start_date": "string",
        "end_date": "string",
        "bullets": {
          "type": "array",
          "items": "string"
        }
      }
    },
    "projects": {
      "type": "array",
      "items": {
        "title": "string",
        "date": "string",
        "tech_stack": "string",
        "description": {
          "type": "array",
          "items": "string"
        }
      }
    },
    "skills": {
      "type": "array",
      "items": {
        "category": "string",
        "items": {
          "type": "array",
          "items": "string"
        }
      }
    }
  }
  

  Expected Output:
  {
  "template_id": 1,
  "data": {
    "name": "Jane Doe",
    "email": "jane.doe@example.com",
    "phone": "123-456-7890",
    "github": "https://github.com/janedoe",
    "linkedin": "https://linkedin.com/in/janedoe",
    "education": [
      {
        "institution": "Massachusetts Institute of Technology",
        "degree": "B.Sc. in Computer Science",
        "date": "2021",
        "details": "Graduated with Honors, GPA: 4.0/4.0, Dean's List (All Semesters)"
      }
    ],
    "experience": [
      {
        "position": "Software Engineer",
        "company": "Tech Innovations Inc.",
        "start_date": "2022-01",
        "end_date": "2024-04",
        "bullets": [
          "Designed and implemented scalable REST APIs using FastAPI and PostgreSQL",
          "Led migration of a monolithic legacy system to a microservices architecture",
          "Optimized database queries, improving response time by 30%",
          "Collaborated cross-functionally with product and UX teams to deliver features ahead of deadlines"
        ]
      }
    ],
    "projects": [
      {
        "title": "Smart Resume Builder",
        "date": "2024",
        "tech_stack": "Python, FastAPI, Jinja2, LaTeX",
        "description": [
          "Built a dynamic resume generation platform integrating LLM-powered suggestions",
          "Developed schema-driven forms for flexible user inputs across different templates",
          "Implemented secure user authentication and resume storage using PostgreSQL and Cloudflare R2"
        ]
      }
    ],
    "skills": [
      {
        "category": "Languages",
        "items": ["Python", "Java", "C", "SQL"]
      },
      {
        "category": "Frameworks",
        "items": ["FastAPI", "Flask", "Spring Boot", "Vue.js"]
      },
      {
        "category": "Tools",
        "items": ["Docker", "Git", "PostgreSQL", "AWS"]
      }
    ]
    }
  }

  

  ---
  '''
  PROMPT= GENERIC_PROMPT + f'''
  Now, given the new input below, apply the same style, structure, and level of detail:

  New Input Data:
  {input}

  Schema:
  {schema}

  Output:
  expect clean enhanced json as in example
  '''
  return PROMPT

def enhance_input(input: dict, db: Session) -> dict:
  template_id = input.get("template_id")
  template = db.get(Template, template_id)
  schema = template.schema_metadata.get("schema")
  contents= create_enhancement_prompt(schema, input)
  response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=contents,
  )
  parsed_response = parse_enhance_response(response.text)
  return parsed_response