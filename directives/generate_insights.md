# Generate Behavioral Insights - SOP

## Purpose
Generate personalized behavioral insights to help users understand their communication patterns and the other party's perspective.

## Inputs
- **User Story**: User's side of the conflict
- **User Messages**: All messages sent by the user
- **Other Party Story**: Other party's perspective
- **Other Party Messages**: Messages from the other party

## Tools/Scripts
- `execution/behavioral_insights.py` - Behavioral insights generator

## Process

### 1. Communication Pattern Analysis
Run `behavioral_insights.analyze_communication_patterns()`:
- Identify communication style (assertive, passive, aggressive, passive-aggressive)
- Detect emotional tone
- Recognize patterns (blaming, deflecting, listening, validating)
- Highlight strengths
- Identify areas for improvement

### 2. Emotional Trigger Identification
Run `behavioral_insights.identify_emotional_triggers()`:
- Detect what triggers strong emotional responses
- Explain why these are triggering (underlying needs, values)
- Document typical responses when triggered

### 3. Expression Suggestions
Run `behavioral_insights.generate_expression_suggestions()`:
- Provide specific ways to communicate more effectively
- Explain why suggested approaches work better
- Give example phrasing using "I" statements

### 4. Understanding Other Party
Run `behavioral_insights.generate_insights_for_other_party()`:
- Help user understand other party's feelings
- Identify underlying needs beyond surface statements
- Show impact of user's actions on other party
- Highlight other party's values

### 5. Package and Deliver
- Combine all insights into comprehensive report
- Store in database (encrypted)
- Present to user in digestible format
- Update as conversation progresses

## Outputs
- **Communication Patterns**: Style, tone, patterns, strengths, improvements
- **Emotional Triggers**: List of triggers with explanations
- **Expression Suggestions**: Actionable communication tips
- **Other Party Insights**: Understanding of other person's perspective

## Edge Cases

### Insufficient Data
- **Trigger**: User has sent < 3 messages
- **Action**: Wait for more conversation before generating insights

### Highly Defensive User
- **Trigger**: User consistently blames, deflects
- **Action**: Frame insights gently, focus on "opportunities" not "problems"

### User Requests Insights Too Early
- **Trigger**: Request before story collection complete
- **Action**: Explain insights work best with full context, offer preliminary insights

## Learnings & Updates

### 2026-02-16
- Initial SOP created
- Gemini excels at empathetic communication analysis
- Users respond well to specific examples vs. general advice
- "I" statement examples are particularly helpful
