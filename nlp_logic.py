import re
import logging
import numpy as np
from typing import Tuple, List, Dict
from transformers import pipeline
from sentence_transformers import SentenceTransformer, util

logger = logging.getLogger(__name__)


class NLPEngine:
    def __init__(self):
        logger.info("Loading Zero-Shot NLP Pipeline & Semantic Scout...")
        self.classifier = pipeline(
            "zero-shot-classification",
            model="sentence-transformers/nli-distilroberta-base-v2",
            device=-1
        )
        self.evidence_scout = SentenceTransformer("all-MiniLM-L6-v2")
        self.labels = [
            "professional experience and execution",
            "academic learning or coursework",
            "theoretical knowledge",
        ]

        # Power verbs: if these exist in the evidence, it's definitely professional execution
        self.power_verbs = [
            "architected",
            "shipped",
            "built",
            "deployed",
            "implemented",
            "integrated",
            "developed",
        ]

    def evaluate_skill_context(self, section_text: str, skill: str, section_name: str) -> Tuple[str, float, str]:
        """
        Uses semantic scouting to find the best bullet point and classify its context.
        Returns: (status, confidence_score, evidence_text)
        """
        # Preserve line-level structure and only strip bullet prefixes from each line.
        bullets = []
        for raw_line in section_text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
            line = raw_line.strip()
            line = re.sub(r"^(?:[•\u2022*\-]+\s*|\d+[\).\s]+\s*)", "", line)
            if len(line) > 5:
                bullets.append(line)
        if not bullets:
            return "Missing", 0.0, ""

        # 1. Semantic scout: find the bullet that best matches the skill
        skill_emb = self.evidence_scout.encode(skill, convert_to_tensor=True)
        bullet_embs = self.evidence_scout.encode(bullets, convert_to_tensor=True)
        cosine_scores = util.cos_sim(skill_emb, bullet_embs).cpu().numpy()[0]

        best_idx = int(np.argmax(cosine_scores))
        best_score = float(cosine_scores[best_idx])
        relevant_bullet = bullets[best_idx]

        # Lower threshold slightly to catch subtle tech stack mentions
        if best_score < 0.35:
            return "Missing", 0.0, ""

        section_name = (section_name or "").lower()
        if section_name == "education":
            return "Academic/Partial", 0.65, relevant_bullet

        # 2. Heuristic override for real hands-on evidence
        bullet_lower = relevant_bullet.lower()
        if any(verb in bullet_lower for verb in self.power_verbs):
            return "Verified Professional", 0.95, relevant_bullet

        # 3. Zero-shot classification
        try:
            result = self.classifier(relevant_bullet, candidate_labels=self.labels)
            top_label = result["labels"][0]
            confidence = float(result["scores"][0])

            if top_label == "professional experience and execution":
                return "Verified Professional", confidence, relevant_bullet
            if top_label == "academic learning or coursework":
                return "Academic/Partial", confidence, relevant_bullet
            return "Missing", confidence, relevant_bullet
        except Exception as e:
            logger.error(f"NLP Classification failed: {e}")
            return "Academic/Partial", 0.6, relevant_bullet

    def evaluate_skills_batch(self, candidates_data: List[dict], skills: List[str], section_name: str) -> List[List[Tuple[str, float, str]]]:
        """
        Evaluates must-have skills for multiple candidates in a single batched operation.
        candidates_data format: [{"text": section_text}]
        Returns a list of evaluations (status, confidence, evidence) for each candidate.
        """
        if not candidates_data or not skills:
            return [[] for _ in candidates_data]

        num_candidates = len(candidates_data)
        num_skills = len(skills)
        
        # Prepare result placeholder: results[candidate_idx][skill_idx]
        results = [[("Missing", 0.0, "") for _ in range(num_skills)] for _ in range(num_candidates)]
        
        # We need to run Zero-Shot Classification on a set of selected bullets.
        # To do that, we collect (candidate_idx, skill_idx, bullet_text) for bullets that don't hit heuristics
        classification_queue = [] # elements: (c_idx, s_idx, bullet_text)
        
        # Pre-encode all skills
        skill_embs = self.evidence_scout.encode(skills, convert_to_tensor=True)
        
        section_name_lower = (section_name or "").lower()

        # Step 1: Find candidates' best bullet points
        for c_idx, candidate in enumerate(candidates_data):
            section_text = candidate.get("text", "")
            bullets = []
            for raw_line in section_text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
                line = raw_line.strip()
                line = re.sub(r"^(?:[•\u2022*\-]+\s*|\d+[\).\s]+\s*)", "", line)
                if len(line) > 5:
                    bullets.append(line)
            
            if not bullets:
                continue

            # Compute embeddings for all bullets of this candidate
            bullet_embs = self.evidence_scout.encode(bullets, convert_to_tensor=True)
            
            # cos_sim dimensions: [num_skills, num_bullets]
            cosine_scores = util.cos_sim(skill_embs, bullet_embs).cpu().numpy()
            
            for s_idx, skill in enumerate(skills):
                # Find the index of the highest score for this skill
                best_idx = int(np.argmax(cosine_scores[s_idx]))
                best_score = float(cosine_scores[s_idx][best_idx])
                relevant_bullet = bullets[best_idx]
                
                # Check semantic threshold
                if best_score < 0.35:
                    results[c_idx][s_idx] = ("Missing", 0.0, "")
                    continue
                
                # Heuristic 1: Education section
                if section_name_lower == "education":
                    results[c_idx][s_idx] = ("Academic/Partial", 0.65, relevant_bullet)
                    continue
                
                # Heuristic 2: Power verbs
                bullet_lower = relevant_bullet.lower()
                if any(verb in bullet_lower for verb in self.power_verbs):
                    results[c_idx][s_idx] = ("Verified Professional", 0.95, relevant_bullet)
                    continue
                
                # Otherwise, queue for zero-shot classification
                classification_queue.append((c_idx, s_idx, relevant_bullet))

        # Step 2: Batch zero-shot classification
        if classification_queue:
            bullets_to_classify = [item[2] for item in classification_queue]
            try:
                # Hugging Face pipeline can accept a list of strings and run them in batch
                classifications = self.classifier(bullets_to_classify, candidate_labels=self.labels, batch_size=32)
                
                # Normalize output format in case pipeline returns list/dict
                if not isinstance(classifications, list):
                    classifications = [classifications]
                
                for idx, (c_idx, s_idx, bullet_text) in enumerate(classification_queue):
                    res = classifications[idx]
                    top_label = res["labels"][0]
                    confidence = float(res["scores"][0])
                    
                    if top_label == "professional experience and execution":
                        status = "Verified Professional"
                    elif top_label == "academic learning or coursework":
                        status = "Academic/Partial"
                    else:
                        status = "Missing"
                        
                    results[c_idx][s_idx] = (status, confidence, bullet_text)
                    
            except Exception as e:
                logger.error(f"NLP Batch Classification failed: {e}")
                # Fallback for all items in the queue
                for c_idx, s_idx, bullet_text in classification_queue:
                    results[c_idx][s_idx] = ("Academic/Partial", 0.6, bullet_text)
                    
        return results
