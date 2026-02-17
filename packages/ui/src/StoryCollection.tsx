import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { Input } from './Input';
import { Button } from './Button';
import { Card } from './Card';

interface StoryCollectionProps {
    onSubmit: (story: string) => void;
    isLoading?: boolean;
    title?: string;
    description?: string;
}

export const StoryCollection: React.FC<StoryCollectionProps> = ({
    onSubmit,
    isLoading = false,
    title = "Tell Your Side of the Story",
    description = "Share your perspective on what happened. Be honest and specific about your feelings and what you'd like to resolve.",
}) => {
    const [story, setStory] = useState('');
    const [errors, setErrors] = useState<{ story?: string }>({});

    const validate = () => {
        const newErrors: { story?: string } = {};

        if (!story.trim()) {
            newErrors.story = 'Please share your story';
        } else if (story.trim().length < 50) {
            newErrors.story = 'Please provide more details (at least 50 characters)';
        }

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleSubmit = () => {
        if (validate()) {
            onSubmit(story.trim());
        }
    };

    return (
        <ScrollView style={styles.container} contentContainerStyle={styles.content}>
            <Card>
                <Text style={styles.title}>{title}</Text>
                <Text style={styles.description}>{description}</Text>

                <View style={styles.tipsContainer}>
                    <Text style={styles.tipsTitle}>Tips for sharing your story:</Text>
                    <Text style={styles.tip}>• Be specific about what happened</Text>
                    <Text style={styles.tip}>• Describe how you felt</Text>
                    <Text style={styles.tip}>• Explain what you'd like to resolve</Text>
                    <Text style={styles.tip}>• Avoid blaming language</Text>
                </View>

                <Input
                    label="Your Story"
                    placeholder="I felt hurt when..."
                    value={story}
                    onChangeText={(text) => {
                        setStory(text);
                        if (errors.story) setErrors({});
                    }}
                    multiline
                    numberOfLines={8}
                    error={errors.story}
                    disabled={isLoading}
                />

                <Text style={styles.charCount}>
                    {story.length} characters {story.length < 50 && `(${50 - story.length} more needed)`}
                </Text>

                <Button
                    title={isLoading ? "Submitting..." : "Continue"}
                    onPress={handleSubmit}
                    disabled={isLoading || story.length < 50}
                    fullWidth
                />

                <Text style={styles.privacyNote}>
                    🔒 Your story is encrypted and only visible to you and the other party.
                </Text>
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
    },
    title: {
        fontSize: 24,
        fontWeight: '700',
        color: '#1F2937',
        marginBottom: 8,
    },
    description: {
        fontSize: 15,
        color: '#6B7280',
        lineHeight: 22,
        marginBottom: 20,
    },
    tipsContainer: {
        backgroundColor: '#EEF2FF',
        borderRadius: 12,
        padding: 16,
        marginBottom: 20,
    },
    tipsTitle: {
        fontSize: 14,
        fontWeight: '600',
        color: '#4F46E5',
        marginBottom: 8,
    },
    tip: {
        fontSize: 13,
        color: '#6366F1',
        marginBottom: 4,
    },
    charCount: {
        fontSize: 12,
        color: '#6B7280',
        marginBottom: 16,
        textAlign: 'right',
    },
    privacyNote: {
        fontSize: 12,
        color: '#6B7280',
        textAlign: 'center',
        marginTop: 16,
        fontStyle: 'italic',
    },
});
