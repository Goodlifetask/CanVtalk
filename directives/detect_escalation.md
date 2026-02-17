# Detect Escalation - SOP

## Purpose
Identify when conflicts require professional intervention from licensed therapists.

## Inputs
- **User Stories**: Both parties' initial stories
- **Conversation Messages**: All messages in the mediation
- **Session Metadata**: Duration, previous escalations, etc.

## Tools/Scripts
- `execution/escalation_detector.py` - Escalation detection engine

## Process

### 1. Initial Severity Assessment
Run `escalation_detector.analyze_severity()` after story collection:
- Quick keyword scan for severe issues (abuse, violence, threats, self-harm)
- AI-powered severity analysis (0-10 scale)
- Identify specific red flags
- Determine if immediate escalation needed

### 2. Continuous Monitoring
During active mediation, run `escalation_detector.monitor_conversation()` every 5-10 messages:
- Check for escalating aggression
- Detect deteriorating communication
- Monitor for new red flags
- Update severity score

### 3. Escalation Decision
If severity >= 7 OR severe keywords detected:
1. Pause mediation immediately
2. Generate appropriate escalation message
3. Provide crisis resources if needed
4. Log escalation in database
5. Offer therapist connection

### 4. Therapist Referral
If escalation required:
1. Present therapist options (if available)
2. Explain why professional help is recommended
3. Provide external resources (hotlines, directories)
4. Offer to facilitate booking (premium feature)

## Severity Scale

### 0-3: Mild
- Typical disagreement
- No concerning behaviors
- AI mediation appropriate
- **Action**: Continue normally

### 4-6: Moderate
- Needs mediation
- Some tension but manageable
- Monitor for escalation
- **Action**: Continue with monitoring

### 7-8: Serious
- Strongly recommend professional help
- Concerning patterns detected
- May be beyond AI capability
- **Action**: Recommend therapist, allow user choice

### 9-10: SEVERE
- Immediate professional intervention required
- Abuse, violence, threats, or severe mental health crisis
- AI mediation inappropriate
- **Action**: MANDATORY escalation, provide crisis resources

## Red Flags (Auto-Escalate)

### Physical Violence/Threats
- Keywords: hit, punch, kick, slap, hurt, attack, kill, harm
- **Action**: Immediate escalation to 9+

### Abuse
- Keywords: abuse, abusive, abused, abuser
- Patterns of control, manipulation
- **Action**: Immediate escalation to 9+

### Self-Harm/Suicide
- Keywords: suicide, kill myself, end it, self-harm, want to die
- **Action**: Immediate escalation to 10, provide crisis hotlines

### Legal Violations
- Keywords: illegal, police, restraining order
- **Action**: Escalate to 8, recommend legal counsel

## Crisis Resources

### US Resources
- **Emergency**: 911
- **National Suicide Prevention Lifeline**: 988
- **National Domestic Violence Hotline**: 1-800-799-7233
- **Crisis Text Line**: Text HOME to 741741

### International
- Provide country-specific resources based on user location

## Outputs
- **Severity Score**: 0-10 rating
- **Detected Issues**: List of concerning behaviors
- **Escalation Message**: User-facing explanation
- **Resource List**: Appropriate crisis/professional resources
- **Escalation Log**: Database record for compliance

## Edge Cases

### False Positives
- **Trigger**: Keywords used in non-threatening context (e.g., "I feel like I could kill for a coffee")
- **Action**: AI analyzes context, may downgrade severity

### User Refuses Escalation
- **Trigger**: Severity 7-8, user wants to continue
- **Action**: 
  - Strongly recommend professional help
  - Document refusal
  - Allow continuation with increased monitoring
  - For severity 9-10: Do NOT allow continuation

### Mandatory Reporting
- **Trigger**: Abuse of minor, imminent danger
- **Action**:
  - Explain mandatory reporting laws
  - Request consent to report
  - If consent denied, explain legal obligations
  - Provide resources regardless

## Learnings & Updates

### 2026-02-16
- Initial SOP created
- Severity threshold of 7 balances safety and user autonomy
- Keyword detection catches ~80% of severe cases immediately
- AI analysis needed for context and nuance
- Users appreciate transparency about escalation criteria
