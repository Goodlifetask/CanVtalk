import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { Card } from './Card';
import { Button } from './Button';
import { Input } from './Input';

interface AgreementSigningProps {
    agreementText: string;
    agreementType: 'legal_disclaimer' | 'mutual_accountability';
    onSign: (signature: string) => void;
    isLoading?: boolean;
}

export const AgreementSigning: React.FC<AgreementSigningProps> = ({
    agreementText,
    agreementType,
    onSign,
    isLoading = false,
}) => {
    const [signature, setSignature] = useState('');
    const [agreed, setAgreed] = useState(false);

    const handleSign = () => {
        if (signature.trim() && agreed) {
            onSign(signature.trim());
        }
    };

    const title = agreementType === 'legal_disclaimer'
        ? 'Legal Disclaimer'
        : 'Mutual Accountability Agreement';

    return (
        <ScrollView style={styles.container} contentContainerStyle={styles.content}>
            <Card>
                <Text style={styles.title}>{title}</Text>

                <View style={styles.agreementBox}>
                    <ScrollView style={styles.agreementScroll}>
                        <Text style={styles.agreementText}>{agreementText}</Text>
                    </ScrollView>
                </View>

                <View style={styles.checkboxContainer}>
                    <Button
                        title={agreed ? "✓" : " "}
                        onPress={() => setAgreed(!agreed)}
                        variant={agreed ? "primary" : "outline"}
                        disabled={isLoading}
                    />
                    <Text style={styles.checkboxLabel}>
                        I have read and agree to the {agreementType === 'legal_disclaimer' ? 'terms' : 'agreement'} above
                    </Text>
                </View>

                <Input
                    label="Electronic Signature"
                    placeholder="Type your full name"
                    value={signature}
                    onChangeText={setSignature}
                    disabled={isLoading || !agreed}
                    autoCapitalize="words"
                />

                <Text style={styles.signatureNote}>
                    By typing your name above, you are providing an electronic signature that is legally binding.
                </Text>

                <Button
                    title={isLoading ? "Signing..." : "Sign Agreement"}
                    onPress={handleSign}
                    disabled={!signature.trim() || !agreed || isLoading}
                    fullWidth
                />

                <Text style={styles.timestamp}>
                    {new Date().toLocaleString()}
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
        marginBottom: 16,
    },
    agreementBox: {
        backgroundColor: '#F3F4F6',
        borderRadius: 12,
        padding: 16,
        marginBottom: 20,
        maxHeight: 300,
    },
    agreementScroll: {
        maxHeight: 268,
    },
    agreementText: {
        fontSize: 13,
        color: '#374151',
        lineHeight: 20,
    },
    checkboxContainer: {
        flexDirection: 'row',
        alignItems: 'center',
        marginBottom: 20,
    },
    checkboxLabel: {
        fontSize: 14,
        color: '#374151',
        marginLeft: 12,
        flex: 1,
    },
    signatureNote: {
        fontSize: 12,
        color: '#6B7280',
        fontStyle: 'italic',
        marginBottom: 16,
    },
    timestamp: {
        fontSize: 11,
        color: '#9CA3AF',
        textAlign: 'center',
        marginTop: 16,
    },
});
