import React, { useState, useEffect } from 'react';
import { View, StyleSheet } from 'react-native';
import { useParams } from 'react-router-dom';
import { MediationChat } from '@amicable/ui';
import { Message } from '@amicable/types';
import { apiClient } from '@amicable/api-client';
import { useAuthStore } from '@amicable/ui/src/stores/useAuthStore';

export default function MediationScreen() {
    const { sessionId } = useParams<{ sessionId: string }>();
    const { user, accessToken } = useAuthStore();
    const [messages, setMessages] = useState<Message[]>([]);
    const [ws, setWs] = useState<WebSocket | null>(null);
    const [isLoading, setIsLoading] = useState(false);

    useEffect(() => {
        if (!sessionId || !accessToken) return;

        // Connect to WebSocket
        const websocket = apiClient.createWebSocket(sessionId, accessToken);

        websocket.onopen = () => {
            console.log('WebSocket connected');
        };

        websocket.onmessage = (event) => {
            const data = JSON.parse(event.data);

            if (data.type === 'message') {
                const newMessage: Message = {
                    id: crypto.randomUUID(),
                    role: data.role,
                    content: data.content,
                    created_at: data.timestamp,
                };
                setMessages((prev) => [...prev, newMessage]);
            }
        };

        websocket.onerror = (error) => {
            console.error('WebSocket error:', error);
        };

        websocket.onclose = () => {
            console.log('WebSocket disconnected');
        };

        setWs(websocket);

        return () => {
            websocket.close();
        };
    }, [sessionId, accessToken]);

    const handleSendMessage = (content: string) => {
        if (!ws || ws.readyState !== WebSocket.OPEN) {
            alert('Not connected to session');
            return;
        }

        ws.send(JSON.stringify({
            type: 'message',
            content,
        }));

        // Optimistically add message to UI
        const newMessage: Message = {
            id: crypto.randomUUID(),
            role: 'user' as any,
            content,
            created_at: new Date().toISOString(),
        };
        setMessages((prev) => [...prev, newMessage]);
    };

    return (
        <View style={styles.container}>
            <MediationChat
                sessionId={sessionId!}
                messages={messages}
                onSendMessage={handleSendMessage}
                isLoading={isLoading}
                currentUserId={user?.id || ''}
            />
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
    },
});
