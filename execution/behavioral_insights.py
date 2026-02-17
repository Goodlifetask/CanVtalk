"""
Behavioral Insights Generator - AI-powered communication analysis.
"""
import google.generativeai as genai
from typing import Dict, List
from config import settings
import json

genai.configure(api_key=settings.GEMINI_API_KEY)


class BehavioralInsightsGenerator:
    """Generate personalized behavioral insights for users."""
    
    def __init__(self):
        self.model = genai.GenerativeModel(
            model_name=settings.GEMINI_MODEL,
            system_instruction="""You are an expert in communication psychology and conflict resolution.
Analyze communication patterns and provide actionable insights to help people communicate better."""
        )
    
    async def analyze_communication_patterns(
        self,
        user_messages: List[str],
        user_story: str,
    ) -> Dict:
        """
        Analyze user's communication patterns.
        
        Args:
            user_messages: List of user's messages in the conversation
            user_story: User's initial story
            
        Returns:
            Dict with communication pattern analysis
        """
        prompt = f"""Analyze this person's communication patterns.

Their initial story:
{user_story}

Their messages in the conversation:
{chr(10).join(user_messages)}

Identify:
1. Communication style (assertive, passive, aggressive, passive-aggressive)
2. Emotional tone (angry, hurt, defensive, calm, etc.)
3. Patterns (blaming, deflecting, listening, validating, etc.)
4. Strengths in their communication
5. Areas for improvement

Respond with JSON:
{{
  "style": "...",
  "emotional_tone": "...",
  "patterns": ["...", "..."],
  "strengths": ["...", "..."],
  "areas_for_improvement": ["...", "..."]
}}"""

        response = await self.model.generate_content_async(prompt)
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return {
                "style": "Unable to analyze",
                "emotional_tone": "Unable to analyze",
                "patterns": [],
                "strengths": [],
                "areas_for_improvement": [],
            }
    
    async def identify_emotional_triggers(
        self,
        user_story: str,
        user_messages: List[str],
        other_party_messages: List[str],
    ) -> List[Dict[str, str]]:
        """
        Identify what triggers emotional responses in the user.
        
        Args:
            user_story: User's story
            user_messages: User's messages
            other_party_messages: Other party's messages
            
        Returns:
            List of triggers with explanations
        """
        prompt = f"""Identify emotional triggers for this person.

Their story:
{user_story}

Their messages:
{chr(10).join(user_messages)}

Other person's messages:
{chr(10).join(other_party_messages)}

Identify:
- What specific words, topics, or behaviors trigger strong emotional reactions
- Why these might be triggering (underlying needs, past experiences, values)
- How they typically respond when triggered

Respond with JSON array:
[
  {{
    "trigger": "Specific trigger",
    "why": "Why it's triggering",
    "typical_response": "How they usually respond"
  }},
  ...
]"""

        response = await self.model.generate_content_async(prompt)
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return []
    
    async def generate_expression_suggestions(
        self,
        user_story: str,
        other_party_perspective: str,
        communication_patterns: Dict,
    ) -> List[Dict[str, str]]:
        """
        Suggest better ways to express themselves to the other party.
        
        Args:
            user_story: User's perspective
            other_party_perspective: Other party's perspective
            communication_patterns: User's communication patterns
            
        Returns:
            List of suggestions with examples
        """
        prompt = f"""Suggest better ways for this person to express themselves.

Their perspective:
{user_story}

Other person's perspective:
{other_party_perspective}

Their communication style: {communication_patterns.get('style', 'unknown')}
Areas for improvement: {', '.join(communication_patterns.get('areas_for_improvement', []))}

Provide 3-5 specific, actionable suggestions:
- What to say differently
- Why it would be more effective
- Example phrasing

Respond with JSON array:
[
  {{
    "suggestion": "What to do differently",
    "why": "Why it's more effective",
    "example": "Example phrasing"
  }},
  ...
]"""

        response = await self.model.generate_content_async(prompt)
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return []
    
    async def generate_insights_for_other_party(
        self,
        user_story: str,
        other_party_story: str,
        other_party_messages: List[str],
    ) -> Dict:
        """
        Help user understand the other party better.
        
        Args:
            user_story: User's story
            other_party_story: Other party's story
            other_party_messages: Other party's messages
            
        Returns:
            Insights about the other party
        """
        prompt = f"""Help this person understand the other party better.

User's perspective:
{user_story}

Other party's perspective:
{other_party_story}

Other party's messages:
{chr(10).join(other_party_messages)}

Provide insights:
1. What the other party might be feeling
2. What they might really need (beyond what they're saying)
3. How the user's actions might be affecting them
4. What the other party values in this situation

Respond with JSON:
{{
  "likely_feelings": ["...", "..."],
  "underlying_needs": ["...", "..."],
  "impact_of_user_actions": "...",
  "their_values": ["...", "..."]
}}"""

        response = await self.model.generate_content_async(prompt)
        
        try:
            return json.loads(response.text.strip())
        except json.JSONDecodeError:
            return {
                "likely_feelings": [],
                "underlying_needs": [],
                "impact_of_user_actions": "",
                "their_values": [],
            }
    
    async def generate_complete_insights(
        self,
        user_story: str,
        user_messages: List[str],
        other_party_story: str,
        other_party_messages: List[str],
    ) -> Dict:
        """
        Generate complete behavioral insights for a user.
        
        Args:
            user_story: User's story
            user_messages: User's messages
            other_party_story: Other party's story
            other_party_messages: Other party's messages
            
        Returns:
            Complete insights package
        """
        # Run all analyses
        communication_patterns = await self.analyze_communication_patterns(
            user_messages, user_story
        )
        
        emotional_triggers = await self.identify_emotional_triggers(
            user_story, user_messages, other_party_messages
        )
        
        expression_suggestions = await self.generate_expression_suggestions(
            user_story, other_party_story, communication_patterns
        )
        
        other_party_insights = await self.generate_insights_for_other_party(
            user_story, other_party_story, other_party_messages
        )
        
        return {
            "communication_patterns": communication_patterns,
            "emotional_triggers": emotional_triggers,
            "expression_suggestions": expression_suggestions,
            "understanding_other_party": other_party_insights,
        }


# Global instance
behavioral_insights_generator = BehavioralInsightsGenerator()
