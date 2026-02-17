import React from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { Card } from './Card';
import { BehavioralInsight } from '@amicable/types';

interface InsightsDashboardProps {
    insights: BehavioralInsight;
}

export const InsightsDashboard: React.FC<InsightsDashboardProps> = ({ insights }) => {
    return (
        <ScrollView style={styles.container} contentContainerStyle={styles.content}>
            <Text style={styles.mainTitle}>Your Behavioral Insights</Text>
            <Text style={styles.subtitle}>
                Understanding your communication patterns can help resolve conflicts more effectively.
            </Text>

            {/* Communication Patterns */}
            <Card style={styles.card}>
                <Text style={styles.sectionTitle}>💬 Communication Style</Text>
                <View style={styles.infoRow}>
                    <Text style={styles.label}>Style:</Text>
                    <Text style={styles.value}>{insights.communication_patterns.style}</Text>
                </View>
                <View style={styles.infoRow}>
                    <Text style={styles.label}>Emotional Tone:</Text>
                    <Text style={styles.value}>{insights.communication_patterns.emotional_tone}</Text>
                </View>

                {insights.communication_patterns.strengths.length > 0 && (
                    <>
                        <Text style={styles.subsectionTitle}>Strengths:</Text>
                        {insights.communication_patterns.strengths.map((strength, index) => (
                            <Text key={index} style={styles.listItem}>✓ {strength}</Text>
                        ))}
                    </>
                )}

                {insights.communication_patterns.areas_for_improvement.length > 0 && (
                    <>
                        <Text style={styles.subsectionTitle}>Areas for Growth:</Text>
                        {insights.communication_patterns.areas_for_improvement.map((area, index) => (
                            <Text key={index} style={styles.listItem}>→ {area}</Text>
                        ))}
                    </>
                )}
            </Card>

            {/* Emotional Triggers */}
            {insights.emotional_triggers.length > 0 && (
                <Card style={styles.card}>
                    <Text style={styles.sectionTitle}>⚡ Emotional Triggers</Text>
                    {insights.emotional_triggers.map((trigger, index) => (
                        <View key={index} style={styles.triggerCard}>
                            <Text style={styles.triggerText}>{trigger.trigger}</Text>
                            <Text style={styles.triggerWhy}>Why: {trigger.why}</Text>
                            <Text style={styles.triggerResponse}>
                                Your typical response: {trigger.typical_response}
                            </Text>
                        </View>
                    ))}
                </Card>
            )}

            {/* Expression Suggestions */}
            {insights.expression_suggestions.length > 0 && (
                <Card style={styles.card}>
                    <Text style={styles.sectionTitle}>💡 Better Ways to Express Yourself</Text>
                    {insights.expression_suggestions.map((suggestion, index) => (
                        <View key={index} style={styles.suggestionCard}>
                            <Text style={styles.suggestionTitle}>{suggestion.suggestion}</Text>
                            <Text style={styles.suggestionWhy}>Why: {suggestion.why}</Text>
                            <View style={styles.exampleBox}>
                                <Text style={styles.exampleLabel}>Example:</Text>
                                <Text style={styles.exampleText}>"{suggestion.example}"</Text>
                            </View>
                        </View>
                    ))}
                </Card>
            )}

            {/* Understanding Other Party */}
            <Card style={styles.card}>
                <Text style={styles.sectionTitle}>🤝 Understanding the Other Person</Text>

                {insights.understanding_other_party.likely_feelings.length > 0 && (
                    <>
                        <Text style={styles.subsectionTitle}>They might be feeling:</Text>
                        {insights.understanding_other_party.likely_feelings.map((feeling, index) => (
                            <Text key={index} style={styles.listItem}>• {feeling}</Text>
                        ))}
                    </>
                )}

                {insights.understanding_other_party.underlying_needs.length > 0 && (
                    <>
                        <Text style={styles.subsectionTitle}>Their underlying needs:</Text>
                        {insights.understanding_other_party.underlying_needs.map((need, index) => (
                            <Text key={index} style={styles.listItem}>• {need}</Text>
                        ))}
                    </>
                )}

                {insights.understanding_other_party.impact_of_user_actions && (
                    <>
                        <Text style={styles.subsectionTitle}>Impact of your actions:</Text>
                        <Text style={styles.impactText}>
                            {insights.understanding_other_party.impact_of_user_actions}
                        </Text>
                    </>
                )}
            </Card>
        </ScrollView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#F9FAFB',
    },
    content: {
        padding: 16,
        paddingBottom: 32,
    },
    mainTitle: {
        fontSize: 28,
        fontWeight: '700',
        color: '#1F2937',
        marginBottom: 8,
    },
    subtitle: {
        fontSize: 15,
        color: '#6B7280',
        marginBottom: 24,
        lineHeight: 22,
    },
    card: {
        marginBottom: 16,
    },
    sectionTitle: {
        fontSize: 20,
        fontWeight: '600',
        color: '#1F2937',
        marginBottom: 16,
    },
    subsectionTitle: {
        fontSize: 14,
        fontWeight: '600',
        color: '#4B5563',
        marginTop: 12,
        marginBottom: 8,
    },
    infoRow: {
        flexDirection: 'row',
        marginBottom: 8,
    },
    label: {
        fontSize: 14,
        fontWeight: '600',
        color: '#6B7280',
        width: 120,
    },
    value: {
        fontSize: 14,
        color: '#1F2937',
        flex: 1,
        textTransform: 'capitalize',
    },
    listItem: {
        fontSize: 14,
        color: '#374151',
        marginBottom: 6,
        lineHeight: 20,
    },
    triggerCard: {
        backgroundColor: '#FEF3C7',
        borderRadius: 12,
        padding: 12,
        marginBottom: 12,
    },
    triggerText: {
        fontSize: 15,
        fontWeight: '600',
        color: '#92400E',
        marginBottom: 6,
    },
    triggerWhy: {
        fontSize: 13,
        color: '#78350F',
        marginBottom: 4,
    },
    triggerResponse: {
        fontSize: 13,
        color: '#78350F',
        fontStyle: 'italic',
    },
    suggestionCard: {
        backgroundColor: '#DBEAFE',
        borderRadius: 12,
        padding: 12,
        marginBottom: 12,
    },
    suggestionTitle: {
        fontSize: 15,
        fontWeight: '600',
        color: '#1E40AF',
        marginBottom: 6,
    },
    suggestionWhy: {
        fontSize: 13,
        color: '#1E3A8A',
        marginBottom: 8,
    },
    exampleBox: {
        backgroundColor: '#FFFFFF',
        borderRadius: 8,
        padding: 10,
    },
    exampleLabel: {
        fontSize: 11,
        fontWeight: '600',
        color: '#6B7280',
        marginBottom: 4,
    },
    exampleText: {
        fontSize: 14,
        color: '#1F2937',
        fontStyle: 'italic',
    },
    impactText: {
        fontSize: 14,
        color: '#374151',
        lineHeight: 20,
        backgroundColor: '#F3F4F6',
        padding: 12,
        borderRadius: 8,
        marginTop: 8,
    },
});
