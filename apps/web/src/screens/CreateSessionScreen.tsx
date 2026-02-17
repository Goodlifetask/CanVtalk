import React, { useState } from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { useNavigate } from 'react-router-dom';
import { StoryCollection } from '@amicable/ui';
import { apiClient } from '@amicable/api-client';

export default function CreateSessionScreen() {
    const navigate = useNavigate();
    const [isLoading, setIsLoading] = useState(false);

    const handleSubmit = async (story: string) => {
        setIsLoading(true);
        try {
            const session = await apiClient.createSession(story);
            // Show invite code to user
            alert(`Session created! Share this code: ${session.invite_code}`);
            navigate(`/mediation/${session.id}`);
        } catch (error: any) {
            alert(error.message || 'Failed to create session');
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <View style={styles.container}>
            <StoryCollection
                onSubmit={handleSubmit}
                isLoading={isLoading}
                title="Start a Mediation Session"
                description="Share your side of the story. You'll receive an invite code to share with the other person."
            />
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
    },
});
