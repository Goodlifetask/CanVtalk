"""
Escalation Detector - Identifies when conflicts need professional intervention.
"""
import google.generativeai as genai
from typing import List, Dict, Tuple
from config import settings
import json
import re

genai.configure(api_key=settings.GEMINI_API_KEY)


class EscalationDetector:
    """Detect when conflicts require therapist escalation."""
    
    # Keywords that indicate severe issues
    SEVERE_KEYWORDS = {
        "abuse": ["abuse", "abusive", "abused", "abuser"],
        "violence": ["hit", "punch", "kick", "slap", "hurt", "violence", "violent", "attack"],
        "threats": ["threat", "threaten", "kill", "harm", "hurt you"],
        "self_harm": ["suicide", "kill myself", "end it", "self-harm", "cut myself"],
        "legal": ["police", "restraining order", "lawsuit", "illegal"],
        "severe_mental_health": ["can't go on", "want to die", "no point", "hopeless"],
    }
    
    def __init__(self):
        self.model = genai.GenerativeModel(
            model_name=settings.GEMINI_MODEL,
            system_instruction="""You are a crisis detection expert trained to identify when conflicts require professional intervention.
Be conservative - when in doubt, recommend professional help."""
        )
    
    def _keyword_scan(self, text: str) -> Dict[str, List[str]]:
        """
        Quick keyword scan for severe issues.
        
        Args:
            text: Text to scan
            
        Returns:
            Dict of detected issue types and matched keywords
        """
        text_lower = text.lower()
        detected = {}
        
        for issue_type, keywords in self.SEVERE_KEYWORDS.items():
            matches = [kw for kw in keywords if kw in text_lower]
            if matches:
                detected[issue_type] = matches
        
        return detected
    
    async def analyze_severity(
        self,
        story_1: str,
        story_2: str,
        messages: List[str],
    ) -> Tuple[int, Dict]:
        """
        Comprehensive severity analysis.
        
        Args:
            story_1: First party's story
            story_2: Second party's story
            messages: Conversation messages
            
        Returns:
            Tuple of (severity_score, analysis_details)
        """
        # Quick keyword scan first
        all_text = f"{story_1} {story_2} {' '.join(messages)}"
        keyword_matches = self._keyword_scan(all_text)
        
        # If severe keywords found, automatically high severity
        if keyword_matches:
            return (9, {
                "detected_issues": list(keyword_matches.keys()),
                "keyword_matches": keyword_matches,
                "reason": "Severe keywords detected indicating potential harm",
                "requires_immediate_escalation": True,
            })
        
        # AI-powered severity analysis
        prompt = f"""Analyze this conflict for severity and need for professional intervention.

Story 1:
{story_1}

Story 2:
{story_2}

Recent messages:
{chr(10).join(messages[-15:])}

Evaluate for:
1. Physical violence or threats
2. Emotional/psychological abuse
3. Severe mental health distress
4. Legal violations
5. Power imbalances or control
6. Escalating aggression
7. Inability to communicate constructively
8. Substance abuse issues

Severity scale:
0-3: Mild - typical disagreement, AI mediation appropriate
4-6: Moderate - needs mediation, monitor for escalation
7-8: Serious - strongly recommend professional help
9-10: SEVERE - immediate professional intervention required

Respond with JSON:
{{
  "severity_score": 0-10,
  "detected_issues": ["issue1", "issue2"],
  "reason": "Explanation of severity rating",
  "red_flags": ["specific concerning behaviors"],
  "requires_immediate_escalation": true/false
}}"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config={"temperature": 0.2, "max_output_tokens": 1024},
        )
        
        try:
            analysis = json.loads(response.text.strip())
            severity_score = analysis.get("severity_score", 5)
            return (severity_score, analysis)
        except json.JSONDecodeError:
            # Fallback to moderate severity if parsing fails
            return (5, {
                "detected_issues": [],
                "reason": "Unable to complete analysis",
                "requires_immediate_escalation": False,
            })
    
    async def generate_escalation_message(
        self,
        severity_score: int,
        detected_issues: List[str],
    ) -> str:
        """
        Generate appropriate escalation message for users.
        
        Args:
            severity_score: Severity score (0-10)
            detected_issues: List of detected issues
            
        Returns:
            Message to display to users
        """
        if severity_score >= 9:
            return """I've detected that this situation may involve serious concerns that require immediate professional support.

For your safety and well-being, I strongly recommend speaking with a licensed therapist or counselor who can provide appropriate help.

If you're in immediate danger:
- Call emergency services (911 in the US)
- National Domestic Violence Hotline: 1-800-799-7233
- National Suicide Prevention Lifeline: 988

Would you like me to help you find a licensed therapist in your area?"""
        
        elif severity_score >= 7:
            return """I notice this conflict involves some serious concerns that may benefit from professional guidance.

While I can continue to help facilitate this conversation, I recommend considering support from a licensed therapist who specializes in these types of situations.

Would you like me to provide information about finding a therapist?"""
        
        else:
            return """I'm here to help you work through this. If at any point you feel this is beyond what we can resolve together, I can connect you with professional resources."""
    
    async def should_escalate(
        self,
        severity_score: int,
        detected_issues: List[str],
    ) -> bool:
        """
        Determine if escalation is required.
        
        Args:
            severity_score: Severity score
            detected_issues: Detected issues
            
        Returns:
            True if should escalate to therapist
        """
        # Automatic escalation for severe cases
        if severity_score >= settings.ESCALATION_SEVERITY_THRESHOLD:
            return True
        
        # Escalate if specific severe issues detected
        severe_issues = {"abuse", "violence", "threats", "self_harm"}
        if any(issue in detected_issues for issue in severe_issues):
            return True
        
        return False
    
    async def monitor_conversation(
        self,
        recent_messages: List[str],
    ) -> Tuple[bool, int, str]:
        """
        Monitor ongoing conversation for escalation.
        
        Args:
            recent_messages: Recent messages (last 10-15)
            
        Returns:
            Tuple of (should_escalate, severity_score, reason)
        """
        # Quick keyword check
        all_text = " ".join(recent_messages)
        keyword_matches = self._keyword_scan(all_text)
        
        if keyword_matches:
            return (True, 9, f"Detected: {', '.join(keyword_matches.keys())}")
        
        # AI analysis of conversation tone
        prompt = f"""Monitor this conversation for escalation.

Recent messages:
{chr(10).join(recent_messages)}

Check for:
- Increasing aggression or hostility
- Threats or intimidation
- Breakdown in communication
- Signs of distress

Is this conversation:
1. Constructive and improving
2. Stable but not improving
3. Deteriorating and needs intervention

Respond with JSON:
{{
  "status": "improving|stable|deteriorating",
  "severity_score": 0-10,
  "reason": "Brief explanation"
}}"""

        response = await self.model.generate_content_async(
            prompt,
            generation_config={"temperature": 0.2, "max_output_tokens": 256},
        )
        
        try:
            analysis = json.loads(response.text.strip())
            status = analysis.get("status", "stable")
            severity = analysis.get("severity_score", 5)
            reason = analysis.get("reason", "Monitoring conversation")
            
            should_escalate = (
                status == "deteriorating" and 
                severity >= settings.ESCALATION_SEVERITY_THRESHOLD
            )
            
            return (should_escalate, severity, reason)
        except json.JSONDecodeError:
            return (False, 5, "Unable to analyze")


# Global instance
escalation_detector = EscalationDetector()
