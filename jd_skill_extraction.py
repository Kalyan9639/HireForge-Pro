import os
import json
import logging
from typing import List
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class JDExtractor:
    def __init__(self, model_name: str = None):
        self.model_name = model_name or os.getenv("GROQ_MODEL_NAME", "openai/gpt-oss-20b")
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            logger.warning("GROQ_API_KEY environment variable is not set!")
        self.client = Groq(api_key=api_key)

    def extract_must_have_skills(self, job_description: str) -> List[str]:
        """
        Uses Groq Cloud to extract a structured list of must-have skills from a JD.
        If the LLM fails, falls back to an empty list.
        """
        prompt = f"""
        Extract the top 10 core technical skills, tools, and frameworks required in the following Job Description.
        Return ONLY a raw JSON list of strings. Do not include markdown formatting or explanation.
        Example output: ["Python", "AWS", "Docker", "FastAPI"]
        
        Job Description:
        {job_description}
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            response_text = response.choices[0].message.content.strip()
            data = json.loads(response_text)
            
            # Extract list from JSON object
            if isinstance(data, list):
                skills = data
            elif isinstance(data, dict):
                # If model wrapped it in an object, try common keys or get the first list value
                if "skills" in data and isinstance(data["skills"], list):
                    skills = data["skills"]
                else:
                    skills = next((v for v in data.values() if isinstance(v, list)), [])
            else:
                skills = []
                
            if isinstance(skills, list):
                return [str(s).strip() for s in skills if s]
            return []
            
        except Exception as e:
            logger.error(f"Phase 1 LLM Extraction failed: {e}. Falling back to empty list.")
            return []