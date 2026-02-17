import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { useAuthStore } from '@amicable/ui/src/stores/useAuthStore';
import LoginScreen from './screens/LoginScreen';
import RegisterScreen from './screens/RegisterScreen';
import DashboardScreen from './screens/DashboardScreen';
import CreateSessionScreen from './screens/CreateSessionScreen';
import JoinSessionScreen from './screens/JoinSessionScreen';
import MediationScreen from './screens/MediationScreen';

function App() {
    const isAuthenticated = useAuthStore((state) => state.isAuthenticated);

    return (
        <div className="app">
            <Routes>
                <Route path="/login" element={<LoginScreen />} />
                <Route path="/register" element={<RegisterScreen />} />

                {/* Protected routes */}
                <Route
                    path="/dashboard"
                    element={isAuthenticated ? <DashboardScreen /> : <Navigate to="/login" />}
                />
                <Route
                    path="/create-session"
                    element={isAuthenticated ? <CreateSessionScreen /> : <Navigate to="/login" />}
                />
                <Route
                    path="/join-session"
                    element={isAuthenticated ? <JoinSessionScreen /> : <Navigate to="/login" />}
                />
                <Route
                    path="/mediation/:sessionId"
                    element={isAuthenticated ? <MediationScreen /> : <Navigate to="/login" />}
                />

                {/* Default route */}
                <Route
                    path="/"
                    element={<Navigate to={isAuthenticated ? "/dashboard" : "/login"} />}
                />
            </Routes>
        </div>
    );
}

export default App;
