import React from 'react';
import { View, Text, StyleSheet, TouchableOpacity } from 'react-native';
import { useNavigate } from 'react-router-dom';
import { Button, Card } from '@amicable/ui';
import { useAuthStore } from '@amicable/ui/src/stores/useAuthStore';

export default function DashboardScreen() {
    const navigate = useNavigate();
    const { user, logout } = useAuthStore();

    return (
        <View style={styles.container}>
            <View style={styles.header}>
                <Text style={styles.title}>Welcome, {user?.full_name || 'User'}!</Text>
                <TouchableOpacity onPress={logout}>
                    <Text style={styles.logoutText}>Logout</Text>
                </TouchableOpacity>
            </View>

            <View style={styles.content}>
                <Card style={styles.card}>
                    <Text style={styles.cardTitle}>Start a New Mediation</Text>
                    <Text style={styles.cardDescription}>
                        Create a new mediation session and invite someone to resolve a conflict together.
                    </Text>
                    <Button
                        title="Create Session"
                        onPress={() => navigate('/create-session')}
                        fullWidth
                    />
                </Card>

                <Card style={styles.card}>
                    <Text style={styles.cardTitle}>Join a Mediation</Text>
                    <Text style={styles.cardDescription}>
                        Have an invite code? Join an existing mediation session.
                    </Text>
                    <Button
                        title="Join Session"
                        onPress={() => navigate('/join-session')}
                        variant="secondary"
                        fullWidth
                    />
                </Card>

                <Card style={styles.card}>
                    <Text style={styles.cardTitle}>Your Subscription</Text>
                    <Text style={styles.cardDescription}>
                        Tier: <Text style={styles.tierText}>{user?.subscription_tier || 'Free'}</Text>
                    </Text>
                    {user?.subscription_tier === 'free' && (
                        <Text style={styles.limitText}>
                            Free tier: 2 sessions per month
                        </Text>
                    )}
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
    header: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        padding: 20,
        backgroundColor: '#FFFFFF',
        borderBottomWidth: 1,
        borderBottomColor: '#E5E7EB',
    },
    title: {
        fontSize: 24,
        fontWeight: '700',
        color: '#1F2937',
    },
    logoutText: {
        fontSize: 14,
        color: '#6366F1',
        fontWeight: '600',
    },
    content: {
        padding: 16,
    },
    card: {
        marginBottom: 16,
        padding: 20,
    },
    cardTitle: {
        fontSize: 20,
        fontWeight: '600',
        color: '#1F2937',
        marginBottom: 8,
    },
    cardDescription: {
        fontSize: 14,
        color: '#6B7280',
        marginBottom: 16,
        lineHeight: 20,
    },
    tierText: {
        fontWeight: '600',
        color: '#6366F1',
        textTransform: 'capitalize',
    },
    limitText: {
        fontSize: 12,
        color: '#9CA3AF',
        marginTop: 4,
    },
});
