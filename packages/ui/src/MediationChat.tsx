import React, { useState, useEffect, useRef } from 'react';
import {
    View,
    Text,
    ScrollView,
    StyleSheet,
    KeyboardAvoidingView,
    Platform,
    ActivityIndicator,
} from 'react-native';
import { Input } from './Input';
import { Button } from './Button';
import { Message, MessageRole } from '@amicable/types';

interface MediationChatProps {
    sessionId: string;
    messages: Message[];
    onSendMessage: (content: string) => void;
    isLoading?: boolean;
    currentUserId: string;
}

export const MediationChat: React.FC<MediationChatProps> = ({
    sessionId,
    messages,
    onSendMessage,
    isLoading = false,
    currentUserId,
}) => {
    const [inputText, setInputText] = useState('');
    const scrollViewRef = useRef<ScrollView>(null);

    useEffect(() => {
        // Scroll to bottom when new messages arrive
        scrollViewRef.current?.scrollToEnd({ animated: true });
    }, [messages]);

    const handleSend = () => {
        if (inputText.trim()) {
            onSendMessage(inputText.trim());
            setInputText('');
        }
    };

    const renderMessage = (message: Message, index: number) => {
        const isAI = message.role === MessageRole.AI_MEDIATOR;
        const isSystem = message.role === MessageRole.SYSTEM;
        const isCurrentUser = message.role === MessageRole.USER; // Simplified for now

        if (isSystem) {
            return (
                <View key={message.id} style={styles.systemMessage}>
                    <Text style={styles.systemMessageText}>{message.content}</Text>
                </View>
            );
        }

        if (isAI) {
            return (
                <View key={message.id} style={styles.aiMessageContainer}>
                    <View style={styles.aiMessageBubble}>
                        <Text style={styles.aiMessageLabel}>AI Mediator</Text>
                        <Text style={styles.messageText}>{message.content}</Text>
                        <Text style={styles.timestamp}>
                            {new Date(message.created_at).toLocaleTimeString()}
                        </Text>
                    </View>
                </View>
            );
        }

        return (
            <View
                key={message.id}
                style={[
                    styles.userMessageContainer,
                    isCurrentUser && styles.currentUserMessageContainer,
                ]}
            >
                <View
                    style={[
                        styles.userMessageBubble,
                        isCurrentUser && styles.currentUserMessageBubble,
                    ]}
                >
                    <Text
                        style={[
                            styles.messageText,
                            isCurrentUser && styles.currentUserMessageText,
                        ]}
                    >
                        {message.content}
                    </Text>
                    <Text
                        style={[
                            styles.timestamp,
                            isCurrentUser && styles.currentUserTimestamp,
                        ]}
                    >
                        {new Date(message.created_at).toLocaleTimeString()}
                    </Text>
                </View>
            </View>
        );
    };

    return (
        <KeyboardAvoidingView
            style={styles.container}
            behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
            keyboardVerticalOffset={100}
        >
            <ScrollView
                ref={scrollViewRef}
                style={styles.messagesContainer}
                contentContainerStyle={styles.messagesContent}
            >
                {messages.map((message, index) => renderMessage(message, index))}
                {isLoading && (
                    <View style={styles.loadingContainer}>
                        <ActivityIndicator size="small" color="#6366F1" />
                        <Text style={styles.loadingText}>AI is thinking...</Text>
                    </View>
                )}
            </ScrollView>

            <View style={styles.inputContainer}>
                <View style={styles.inputWrapper}>
                    <Input
                        placeholder="Type your message..."
                        value={inputText}
                        onChangeText={setInputText}
                        multiline
                        numberOfLines={2}
                    />
                </View>
                <Button
                    title="Send"
                    onPress={handleSend}
                    disabled={!inputText.trim() || isLoading}
                />
            </View>
        </KeyboardAvoidingView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#F9FAFB',
    },
    messagesContainer: {
        flex: 1,
    },
    messagesContent: {
        padding: 16,
    },
    systemMessage: {
        alignItems: 'center',
        marginVertical: 8,
    },
    systemMessageText: {
        fontSize: 12,
        color: '#6B7280',
        fontStyle: 'italic',
        textAlign: 'center',
        paddingHorizontal: 16,
    },
    aiMessageContainer: {
        marginVertical: 8,
        alignItems: 'flex-start',
    },
    aiMessageBubble: {
        backgroundColor: '#EEF2FF',
        borderRadius: 16,
        borderTopLeftRadius: 4,
        padding: 12,
        maxWidth: '80%',
        borderWidth: 1,
        borderColor: '#C7D2FE',
    },
    aiMessageLabel: {
        fontSize: 11,
        fontWeight: '600',
        color: '#6366F1',
        marginBottom: 4,
    },
    userMessageContainer: {
        marginVertical: 8,
        alignItems: 'flex-start',
    },
    currentUserMessageContainer: {
        alignItems: 'flex-end',
    },
    userMessageBubble: {
        backgroundColor: '#E5E7EB',
        borderRadius: 16,
        borderTopLeftRadius: 4,
        padding: 12,
        maxWidth: '80%',
    },
    currentUserMessageBubble: {
        backgroundColor: '#6366F1',
        borderTopLeftRadius: 16,
        borderTopRightRadius: 4,
    },
    messageText: {
        fontSize: 15,
        color: '#1F2937',
        lineHeight: 20,
    },
    currentUserMessageText: {
        color: '#FFFFFF',
    },
    timestamp: {
        fontSize: 10,
        color: '#6B7280',
        marginTop: 4,
    },
    currentUserTimestamp: {
        color: '#E0E7FF',
    },
    loadingContainer: {
        flexDirection: 'row',
        alignItems: 'center',
        marginVertical: 8,
        paddingHorizontal: 16,
    },
    loadingText: {
        marginLeft: 8,
        fontSize: 14,
        color: '#6B7280',
        fontStyle: 'italic',
    },
    inputContainer: {
        flexDirection: 'row',
        padding: 16,
        backgroundColor: '#FFFFFF',
        borderTopWidth: 1,
        borderTopColor: '#E5E7EB',
        alignItems: 'flex-end',
    },
    inputWrapper: {
        flex: 1,
        marginRight: 8,
    },
});
