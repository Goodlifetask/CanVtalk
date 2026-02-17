import React, { useState } from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { useNavigate } from 'react-router-dom';
import { Input, Button, Card, StoryCollection } from '@amicable/ui';
import { apiClient } from '@amicable/api-client';

export default function JoinSessionScreen() {
    const navigate = useNavigate();
    const [inviteCode, setInviteCode] = useState('');
    const [showStoryCollection, setShowStoryCollection] = useState(false);
    const [isLoading, setIsLoading] = useState(false);

    const handleJoinSession = async (story: string) => {
        setIsLoading(true);
        try {
            const session = await apiClient.joinSession(inviteCode, story);
            navigate(`/mediation/${session.id}`);
        } catch (error: any) {
            alert(error.message || 'Failed to join session');
        } finally {
            setIsLoading(false);
        }
    };

    if (showStoryCollection) {
        return (
            <View style={styles.container}>
                <StoryCollection
                    onSubmit={handleJoinSession}
                    isLoading={isLoading}
                    title="Share Your Perspective"
                    description="Now share your side of the story before entering the mediation."
                />
            </View>
        );
    }

    return (
        <View style={styles.container}>
            <View style={styles.content}>
                <Text style={styles.title}>Join Mediation Session</Text>
                <Text style={styles.subtitle}>Enter the invite code shared with you</Text>

                <Card style={styles.card}>
                    <Input
                        label="Invite Code"
                        placeholder="abc123xyz"
                        value={inviteCode}
                        onChangeText={setInviteCode}
                        autoCapitalize="none"
                    />

                    <Button
                        title="Continue"
                        onPress={() => setShowStoryCollection(true)}
                        disabled={!inviteCode.trim()}
                        fullWidth
                    />
                </Card>
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#F9FAFB',
    },
    content: {
        flex: 1,
        alignItems: 'center',
        justifyContent: 'center',
        padding: 16,
    },
    title: {
        fontSize: 28,
        fontWeight: '700',
        color: '#1F2937',
        textAlign: 'center',
        marginBottom: 8,
    },
    subtitle: {
        fontSize: 16,
        color: '#6B7280',
        textAlign: 'center',
        marginBottom: 32,
    },
    card: {
        width: '100%',
        maxWidth: 400,
        padding: 24,
    },
});
