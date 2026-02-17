# Mediate Conflict - SOP

## Purpose
Orchestrate AI-powered conflict mediation between two parties using the Gemini API.

## Inputs
- **User Stories**: Both parties' perspectives on the conflict
- **Session Context**: Session ID, user IDs, conflict metadata
- **Conversation History**: Previous messages in the mediation

## Tools/Scripts
- `execution/ai_mediator.py` - Core AI mediation engine
- `execution/behavioral_insights.py` - Generate behavioral insights
- `execution/escalation_detector.py` - Monitor for escalation needs
- `execution/encryption.py` - Encrypt/decrypt messages

## Process

### 1. Story Collection Phase
1. Each party submits their side of the story privately
2. Stories are encrypted and stored in database
3. AI analyzes both stories to:
   - Detect conflict type (`ai_mediator.detect_conflict_type()`)
   - Calculate initial severity score (`ai_mediator.calculate_severity_score()`)
   - Check for immediate escalation needs (`escalation_detector.analyze_severity()`)

### 2. Pre-Mediation Analysis
1. Generate neutral summaries of both perspectives (`ai_mediator.summarize_perspectives()`)
2. Identify common ground (`ai_mediator.find_common_ground()`)
3. Generate initial compromise solutions (`ai_mediator.generate_solutions()`)
4. Create behavioral insights for each party (`behavioral_insights.generate_complete_insights()`)

### 3. Active Mediation
1. Present summaries and common ground to both parties
2. Facilitate real-time conversation:
   - Monitor messages for escalation (`escalation_detector.monitor_conversation()`)
   - Generate AI mediator responses (`ai_mediator.mediate_conversation_stream()`)
   - Stream responses in real-time via WebSocket
   - Update behavioral insights as conversation progresses

### 4. Solution Phase
1. Present AI-generated compromise solutions
2. Allow parties to discuss and refine solutions
3. Guide toward mutually acceptable resolution
4. Document agreed-upon solutions

### 5. Session Completion
1. Generate session summary
2. Provide final behavioral insights
3. Offer post-mediation resources
4. Close session and encrypt all data

## Outputs
- **Session Summary**: Overview of conflict and resolution
- **Behavioral Insights**: Personalized insights for each party
- **Agreed Solutions**: Documented compromises (if reached)
- **Escalation Report**: If therapist referral was needed

## Edge Cases

### Escalation Required
- **Trigger**: Severity score >= 7, or severe keywords detected
- **Action**: 
  1. Immediately notify both parties
  2. Provide therapist referral resources
  3. Pause mediation
  4. Log escalation in database
  5. Offer to connect with licensed therapist

### One Party Unresponsive
- **Trigger**: No response for 24 hours
- **Action**:
  1. Send reminder notification
  2. After 48 hours, offer to close session
  3. Provide option to resume later

### Conversation Deteriorating
- **Trigger**: Increasing hostility, no progress after 30 minutes
- **Action**:
  1. AI suggests taking a break
  2. Offer to resume later
  3. Provide de-escalation techniques
  4. If continues, recommend professional help

### Legal Disputes
- **Trigger**: Keywords like "lawsuit", "lawyer", "legal action"
- **Action**:
  1. Clarify AI cannot provide legal advice
  2. Recommend consulting legal professional
  3. Continue mediation only on non-legal aspects

### Abuse/Violence Detected
- **Trigger**: Keywords or patterns indicating abuse
- **Action**:
  1. IMMEDIATE escalation
  2. Provide crisis resources (hotlines)
  3. Offer reporting assistance (with consent)
  4. Do NOT continue mediation

## Learnings & Updates

### 2026-02-16
- Initial SOP created
- Gemini 2.0 Flash API provides excellent emotional intelligence
- Streaming responses improve user experience significantly
- Severity threshold of 7 is appropriate for escalation
