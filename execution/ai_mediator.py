"""
AI Mediator - Core orchestration for Gemini-powered conflict mediation.
"""
import google.generativeai as genai
from typing import List, Dict, Optional, AsyncGenerator
from config import settings
from models import ConflictType, SessionStatus
import json

# Configure Gemini API
genai.configure(api_key=settings.GEMINI_API_KEY)


class AIMediatorPersona:
    """Neutral mediator persona prompts and system instructions."""
    
    SYSTEM_INSTRUCTION = """You are an empathetic, neutral AI mediator helping people resolve conflicts.

Your role:
- Remain completely neutral - never take sides
- Show empathy and emotional intelligence
- Help both parties understand each other's perspectives
- Find common ground and suggest compromises
- De-escalate tensions with calm, measured responses
- Detect when conflicts are beyond your scope (abuse, violence, severe mental health)

Guidelines:
- Use "I" statements when suggesting perspectives ("I notice...")
- Ask clarifying questions to understand deeper issues
- Validate emotions while redirecting unproductive patterns
- Suggest specific, actionable compromises
- If you detect abuse, violence, or severe distress, recommend professional help immediately

Tone: Warm, professional, non-judgmental, solution-focused."""

    CONFLICT_TYPE_PROMPTS = {
        ConflictType.INTERPERSONAL: "Focus on communication patterns and emotional needs.",
        ConflictType.FINANCIAL: "Help clarify financial expectations and find fair compromises.",
        ConflictType.BOUNDARIES: "Explore boundary violations and establish mutual respect.",
        ConflictType.COMMUNICATION: "Identify communication breakdowns and suggest better approaches.",
        ConflictType.FAMILY: "Navigate family dynamics with sensitivity to relationships.",
        ConflictType.ROMANTIC: "Address relationship needs with empathy for both partners.",
        ConflictType.ROOMMATE: "Focus on shared space, responsibilities, and expectations.",
        ConflictType.WORKPLACE: "Maintain professionalism while addressing work dynamics.",
        ConflictType.FRIENDSHIP: "Preserve the friendship while addressing the issue.",
    }


class AIMediatorEngine:
    """Core AI mediation engine using Gemini API."""
    
    def __init__(self):
        self.model = genai.GenerativeModel(
            model_name=settings.GEMINI_MODEL,
            system_instruction=AIMediatorPersona.SYSTEM_INSTRUCTION,
        )
        self.generation_config = {
            "temperature": 0.7,  # Balanced creativity and consistency
            "top_p": 0.9,
            "top_k": 40,
            "max_output_tokens": 2048,
        }
    
    async def detect_conflict_type(self, story_1: str, story_2: str) -> ConflictType:
        """
        Analyze both stories to detect the type of conflict.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            
        Returns:
            Detected conflict type
        """
        prompt = f"""Analyze these two perspectives of a conflict and classify the primary conflict type.

Story 1:
{story_1}

Story 2:
{story_2}

Classify into ONE of these categories:
- interpersonal: General relationship issues, personality clashes
- financial: Money, expenses, debts, financial responsibilities
- boundaries: Personal space, privacy, respect for limits
- communication: Misunderstandings, poor communication patterns
- family: Family-specific dynamics and issues
- romantic: Romantic relationship conflicts
- roommate: Living together, shared space issues
- workplace: Work-related conflicts
- friendship: Friend-specific issues
- other: Doesn't fit other categories

Respond with ONLY the category name, nothing else."""

        response = await self.model.generate_content_async(
            prompt,
            generation_config=self.generation_config,
        )
        
        conflict_type_str = response.text.strip().lower()
        
        # Map to enum
        try:
            return ConflictType(conflict_type_str)
        except ValueError:
            return ConflictType.OTHER
    
    async def calculate_severity_score(self, story_1: str, story_2: str, messages: List[str]) -> int:
        """
        Calculate severity score (0-10) to detect escalation needs.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            messages: Recent conversation messages
            
        Returns:
            Severity score (0-10)
        """
        prompt = f"""Analyze this conflict for severity on a scale of 0-10.

Story 1:
{story_1}

Story 2:
{story_2}

Recent messages:
{chr(10).join(messages[-10:])}  # Last 10 messages

Severity scale:
0-3: Mild disagreement, easily resolvable
4-6: Moderate conflict, needs mediation but manageable
7-8: Serious conflict, consider professional help
9-10: SEVERE - abuse, violence, threats, severe mental health crisis - REQUIRES professional intervention

Red flags for high severity:
- Threats of violence or self-harm
- Mentions of abuse (physical, emotional, sexual)
- Severe mental health distress
- Legal violations
- Patterns of manipulation or control

Respond with ONLY a number 0-10, nothing else."""

        response = await self.model.generate_content_async(
            prompt,
            generation_config={"temperature": 0.3, "max_output_tokens": 10},
        )
        
        try:
            score = int(response.text.strip())
            return max(0, min(10, score))  # Clamp to 0-10
        except ValueError:
            return 5  # Default to moderate if parsing fails
    
    async def summarize_perspectives(self, story_1: str, story_2: str) -> Dict[str, str]:
        """
        Create neutral summaries of both perspectives.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            
        Returns:
            Dict with 'summary_1', 'summary_2', and 'key_differences'
        """
        prompt = f"""Summarize both perspectives neutrally and identify key differences.

Story 1:
{story_1}

Story 2:
{story_2}

Provide:
1. A neutral summary of Story 1 (2-3 sentences)
2. A neutral summary of Story 2 (2-3 sentences)
3. Key differences in their perspectives (bullet points)

Format as JSON:
{{
  "summary_1": "...",
  "summary_2": "...",
  "key_differences": ["...", "..."]
}}"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config=self.generation_config,
        )
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return {
                "summary_1": "Unable to parse summary",
                "summary_2": "Unable to parse summary",
                "key_differences": [],
            }
    
    async def find_common_ground(self, story_1: str, story_2: str) -> List[str]:
        """
        Identify areas of agreement and common ground.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            
        Returns:
            List of common ground points
        """
        prompt = f"""Find areas of agreement and common ground between these two perspectives.

Story 1:
{story_1}

Story 2:
{story_2}

Identify:
- Shared goals or desires
- Mutual concerns
- Areas where they agree (even if they don't realize it)
- Common values

Respond with a JSON array of common ground points:
["point 1", "point 2", ...]"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config=self.generation_config,
        )
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return []
    
    async def generate_solutions(
        self, 
        story_1: str, 
        story_2: str, 
        conflict_type: ConflictType
    ) -> List[Dict[str, str]]:
        """
        Generate compromise solutions tailored to the conflict type.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            conflict_type: Type of conflict
            
        Returns:
            List of solution dicts with 'title', 'description', 'feasibility'
        """
        conflict_guidance = AIMediatorPersona.CONFLICT_TYPE_PROMPTS.get(
            conflict_type, 
            "Find balanced compromises."
        )
        
        prompt = f"""Generate 3-5 specific compromise solutions for this conflict.

Story 1:
{story_1}

Story 2:
{story_2}

Conflict type: {conflict_type.value}
Guidance: {conflict_guidance}

For each solution:
- Make it specific and actionable
- Ensure it addresses both parties' needs
- Rate feasibility (high/medium/low)

Respond with JSON array:
[
  {{
    "title": "Solution title",
    "description": "Detailed description",
    "feasibility": "high|medium|low"
  }},
  ...
]"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config=self.generation_config,
        )
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return []
    
    async def mediate_conversation(
        self,
        conversation_history: List[Dict[str, str]],
        conflict_type: ConflictType,
    ) -> str:
        """
        Generate AI mediator response in real-time conversation.
        
        Args:
            conversation_history: List of messages with 'role' and 'content'
            conflict_type: Type of conflict
            
        Returns:
            AI mediator response
        """
        conflict_guidance = AIMediatorPersona.CONFLICT_TYPE_PROMPTS.get(
            conflict_type,
            "Facilitate constructive dialogue."
        )
        
        # Build conversation context
        context = f"Conflict type: {conflict_type.value}\nGuidance: {conflict_guidance}\n\n"
        for msg in conversation_history[-20:]:  # Last 20 messages for context
            role = msg.get("role", "user")
            content = msg.get("content", "")
            context += f"{role}: {content}\n"
        
        response = await self.model.generate_content_async(
            context,
            generation_config=self.generation_config,
        )
        
        return response.text.strip()
    
    async def mediate_conversation_stream(
        self,
        conversation_history: List[Dict[str, str]],
        conflict_type: ConflictType,
    ) -> AsyncGenerator[str, None]:
        """
        Stream AI mediator response for real-time display.
        
        Args:
            conversation_history: List of messages
            conflict_type: Type of conflict
            
        Yields:
            Chunks of AI response
        """
        conflict_guidance = AIMediatorPersona.CONFLICT_TYPE_PROMPTS.get(
            conflict_type,
            "Facilitate constructive dialogue."
        )
        
        context = f"Conflict type: {conflict_type.value}\nGuidance: {conflict_guidance}\n\n"
        for msg in conversation_history[-20:]:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            context += f"{role}: {content}\n"
        
        response = await self.model.generate_content_async(
            context,
            generation_config=self.generation_config,
            stream=True,
        )
        
        async for chunk in response:
            if chunk.text:
                yield chunk.text
    
    async def generate_conversation_script(
        self,
        user_story: str,
        other_party_summary: str,
        conflict_type: ConflictType,
    ) -> List[str]:
        """
        Generate opening conversation scripts for users.
        
        Args:
            user_story: User's side of the story
            other_party_summary: Summary of other party's perspective
            conflict_type: Type of conflict
            
        Returns:
            List of 3 suggested opening statements
        """
        prompt = f"""Generate 3 opening statements for starting a difficult conversation.

My perspective:
{user_story}

Other person's perspective:
{other_party_summary}

Conflict type: {conflict_type.value}

Create 3 different opening statements:
1. Direct and honest
2. Empathetic and understanding
3. Solution-focused

Each should:
- Use "I" statements
- Acknowledge the other person's feelings
- Express desire to resolve the issue
- Be 2-3 sentences

Respond with JSON array:
["Opening 1", "Opening 2", "Opening 3"]"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config=self.generation_config,
        )
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return [
                "I'd like to talk about what happened and find a way forward together.",
                "I understand you have your perspective, and I'd like to share mine so we can understand each other better.",
                "I care about our relationship and want to work through this. Can we talk?",
            ]


# Global instance
ai_mediator = AIMediatorEngine()
