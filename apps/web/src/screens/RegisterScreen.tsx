import React, { useState } from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { useNavigate, Link } from 'react-router-dom';
import { Input, Button, Card } from '@amicable/ui';
import { useAuthStore } from '@amicable/ui/src/stores/useAuthStore';

export default function RegisterScreen() {
    const navigate = useNavigate();
    const { register, isLoading, error, clearError } = useAuthStore();

    const [fullName, setFullName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [confirmPassword, setConfirmPassword] = useState('');
    const [errors, setErrors] = useState<{
        fullName?: string;
        email?: string;
        password?: string;
        confirmPassword?: string;
    }>({});

    const validate = () => {
        const newErrors: typeof errors = {};

        if (!fullName.trim()) {
            newErrors.fullName = 'Full name is required';
        }

        if (!email.trim()) {
            newErrors.email = 'Email is required';
        } else if (!/\S+@\S+\.\S+/.test(email)) {
            newErrors.email = 'Email is invalid';
        }

        if (!password) {
            newErrors.password = 'Password is required';
        } else if (password.length < 8) {
            newErrors.password = 'Password must be at least 8 characters';
        }

        if (password !== confirmPassword) {
            newErrors.confirmPassword = 'Passwords do not match';
        }

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleRegister = async () => {
        if (!validate()) return;

        try {
            await register(email, password, fullName);
            navigate('/dashboard');
        } catch (err) {
            // Error is handled by store
        }
    };

    return (
        <View style={styles.container}>
            <View style={styles.content}>
                <Text style={styles.title}>Create Account</Text>
                <Text style={styles.subtitle}>Join Amicable to start resolving conflicts</Text>

                <Card style={styles.card}>
                    <Input
                        label="Full Name"
                        placeholder="John Doe"
                        value={fullName}
                        onChangeText={(text) => {
                            setFullName(text);
                            if (errors.fullName) setErrors({ ...errors, fullName: undefined });
                            clearError();
                        }}
                        error={errors.fullName}
                        disabled={isLoading}
                    />

                    <Input
                        label="Email"
                        placeholder="your@email.com"
                        value={email}
                        onChangeText={(text) => {
                            setEmail(text);
                            if (errors.email) setErrors({ ...errors, email: undefined });
                            clearError();
                        }}
                        error={errors.email}
                        disabled={isLoading}
                        autoCapitalize="none"
                        keyboardType="email-address"
                    />

                    <Input
                        label="Password"
                        placeholder="••••••••"
                        value={password}
                        onChangeText={(text) => {
                            setPassword(text);
                            if (errors.password) setErrors({ ...errors, password: undefined });
                            clearError();
                        }}
                        secureTextEntry
                        error={errors.password}
                        disabled={isLoading}
                    />

                    <Input
                        label="Confirm Password"
                        placeholder="••••••••"
                        value={confirmPassword}
                        onChangeText={(text) => {
                            setConfirmPassword(text);
                            if (errors.confirmPassword) setErrors({ ...errors, confirmPassword: undefined });
                            clearError();
                        }}
                        secureTextEntry
                        error={errors.confirmPassword}
                        disabled={isLoading}
                    />

                    {error && <Text style={styles.errorText}>{error}</Text>}

                    <Button
                        title={isLoading ? "Creating account..." : "Sign Up"}
                        onPress={handleRegister}
                        disabled={isLoading}
                        fullWidth
                    />

                    <View style={styles.linkContainer}>
                        <Text style={styles.linkText}>Already have an account? </Text>
                        <Link to="/login" style={styles.link}>
                            Log in
                        </Link>
                    </View>
                </Card>
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#F9FAFB',
        alignItems: 'center',
        justifyContent: 'center',
        padding: 16,
    },
    content: {
        width: '100%',
        maxWidth: 400,
    },
    title: {
        fontSize: 32,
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
        padding: 24,
    },
    errorText: {
        fontSize: 14,
        color: '#EF4444',
        marginBottom: 16,
        textAlign: 'center',
    },
    linkContainer: {
        flexDirection: 'row',
        justifyContent: 'center',
        marginTop: 16,
    },
    linkText: {
        fontSize: 14,
        color: '#6B7280',
    },
    link: {
        fontSize: 14,
        color: '#6366F1',
        fontWeight: '600',
        textDecorationLine: 'none',
    },
});
