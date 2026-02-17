/**
 * Shared TypeScript types for Amicable
 */

export enum UserRole {
    USER = 'user',
    THERAPIST = 'therapist',
    ADMIN = 'admin',
}

export enum SubscriptionTier {
    FREE = 'free',
    PREMIUM = 'premium',
    THERAPIST = 'therapist',
}

export enum SessionStatus {
    PENDING = 'pending',
    STORY_COLLECTION = 'story_collection',
    ACTIVE = 'active',
    PAUSED = 'paused',
    COMPLETED = 'completed',
    ESCALATED = 'escalated',
    CANCELLED = 'cancelled',
}

export enum ConflictType {
    INTERPERSONAL = 'interpersonal',
    FINANCIAL = 'financial',
    BOUNDARIES = 'boundaries',
    COMMUNICATION = 'communication',
    FAMILY = 'family',
    ROMANTIC = 'romantic',
    ROOMMATE = 'roommate',
    WORKPLACE = 'workplace',
    FRIENDSHIP = 'friendship',
    OTHER = 'other',
}

export enum MessageRole {
    USER = 'user',
    AI_MEDIATOR = 'ai_mediator',
    SYSTEM = 'system',
}

export interface User {
    id: string;
    email: string;
    full_name?: string;
    role: UserRole;
    subscription_tier: SubscriptionTier;
    is_verified: boolean;
    created_at: string;
}

export interface MediationSession {
    id: string;
    status: SessionStatus;
    conflict_type?: ConflictType;
    severity_score: number;
    invite_code: string;
    created_at: string;
    started_at?: string;
}

export interface Message {
    id: string;
    role: MessageRole;
    content: string;
    created_at: string;
}

export interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: string;
}

export interface BehavioralInsight {
    communication_patterns: {
        style: string;
        emotional_tone: string;
        patterns: string[];
        strengths: string[];
        areas_for_improvement: string[];
    };
    emotional_triggers: Array<{
        trigger: string;
        why: string;
        typical_response: string;
    }>;
    expression_suggestions: Array<{
        suggestion: string;
        why: string;
        example: string;
    }>;
    understanding_other_party: {
        likely_feelings: string[];
        underlying_needs: string[];
        impact_of_user_actions: string;
        their_values: string[];
    };
}
