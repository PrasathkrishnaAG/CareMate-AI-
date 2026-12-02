/**
 * CareMate AI — Root Application Component
 * - Shows LoginPage / RegisterPage if not authenticated
 * - Routes to Patient dashboard or Caregiver portal based on role
 */
import React, { useState, useEffect, useCallback } from 'react';
import { Pill, Camera, Calendar, HeartHandshake } from 'lucide-react';
import { Header } from './components/Header';
import { PatientHome } from './pages/PatientHome';
import { WoundScreening } from './pages/WoundScreening';
import { Appointments } from './pages/Appointments';
import { HealthCamps } from './pages/HealthCamps';
import { CaregiverPortal } from './pages/CaregiverPortal';
import { LoginPage } from './pages/LoginPage';
import { RegisterPage } from './pages/RegisterPage';
import { useAuth } from './context/AuthContext';
import { DailyScheduleItem, DailyGuidance, HydrationData, api } from './services/api';

type PatientTab = 'home' | 'wound' | 'appointments' | 'camps';
type AuthPage   = 'login' | 'register';

export const App: React.FC = () => {
  const { user, isAuthenticated } = useAuth();
  const [authPage, setAuthPage]   = useState<AuthPage>('login');
  const [activeTab, setActiveTab] = useState<PatientTab>('home');

  // ── Patient state ────────────────────────────────────────────────────────
  const [schedule, setSchedule]       = useState<DailyScheduleItem[]>([]);
  const [guidance, setGuidance]       = useState<DailyGuidance | null>(null);
  const [hydration, setHydration]     = useState<HydrationData | null>(null);
  const [patientInfo, setPatientInfo] = useState<{ name: string; age: number; caregiverId?: number } | null>(null);

  // ── Caregiver state ──────────────────────────────────────────────────────
  // When a caregiver has multiple patients, they can switch here
  const [activePatientId, setActivePatientId] = useState<number | null>(null);

  // Resolved IDs
  const patientId   = user?.role === 'patient'    ? user.userId : (activePatientId ?? 1);
  const caregiverId = user?.role === 'caregiver'  ? user.userId : (patientInfo?.caregiverId ?? 0);

  // ── Refresh patient data ─────────────────────────────────────────────────
  const refreshData = useCallback(async () => {
    if (!isAuthenticated || user?.role !== 'patient') return;
    const pid = user.userId;
    try {
      const [schedData, guideData, hydData, patResp] = await Promise.all([
        api.getTodaySchedule(pid),
        api.getDailyGuidance(pid),
        api.getHydration(pid),
        fetch(`/api/v1/auth/patients/${pid}`)
          .then(r => r.ok ? r.json() : null)
          .catch(() => null),
      ]);
      setSchedule(schedData);
      setGuidance(guideData);
      setHydration(hydData);
      if (patResp) {
        setPatientInfo({
          name: patResp.name,
          age: patResp.age,
          caregiverId: patResp.caregiverId ?? undefined,
        });
      }
    } catch (e) {
      console.error('Error refreshing patient state', e);
    }
  }, [isAuthenticated, user]);

  // On patient link change, re-fetch patient record to pick up new caregiverId
  const handleLinkChanged = useCallback(() => {
    refreshData();
  }, [refreshData]);

  useEffect(() => {
    if (isAuthenticated && user?.role === 'patient') refreshData();
  }, [isAuthenticated, user, refreshData]);

  // When caregiver loads, default active patient to their first linked patient
  useEffect(() => {
    if (!isAuthenticated || user?.role !== 'caregiver') return;
    api.getCaregiverPatients(user.userId).then(patients => {
      if (patients.length > 0 && activePatientId === null) {
        setActivePatientId(patients[0].patientId);
      }
    }).catch(() => {});
  }, [isAuthenticated, user]);

  // ── Not authenticated ────────────────────────────────────────────────────
  if (!isAuthenticated) {
    return <LoginPage />;
  }

  // ── Caregiver dashboard ──────────────────────────────────────────────────
  if (user?.role === 'caregiver') {
    const selectedPatientId = activePatientId ?? 1;
    return (
      <div className="min-h-screen bg-slate-100 flex flex-col font-['Plus_Jakarta_Sans',sans-serif]">
        <Header />
        <main className="flex-1 max-w-4xl w-full mx-auto p-4 sm:p-6">
          <CaregiverPortal
            caregiverId={user.userId}
            patientId={selectedPatientId}
            onPatientChange={setActivePatientId}
            patientName={
              activePatientId
                ? undefined   // CaregiverPortal will show the right name from its patients list
                : user.name
            }
          />
        </main>
      </div>
    );
  }

  // ── Patient dashboard ────────────────────────────────────────────────────
  return (
    <div className="min-h-screen bg-slate-100 flex flex-col font-['Plus_Jakarta_Sans',sans-serif]">
      <Header
        patientName={patientInfo?.name || user?.name}
        patientAge={patientInfo?.age}
      />

      <main className="flex-1 max-w-4xl w-full mx-auto p-4 sm:p-6">
        {activeTab === 'home' && (
          <PatientHome
            patientId={patientId}
            schedule={schedule}
            guidance={guidance}
            hydration={hydration}
            onRefresh={refreshData}
            caregiverId={caregiverId || undefined}
            onLinkChanged={handleLinkChanged}
          />
        )}
        {activeTab === 'wound'        && <WoundScreening patientId={patientId} />}
        {activeTab === 'appointments' && <Appointments patientId={patientId} />}
        {activeTab === 'camps'        && <HealthCamps />}
      </main>

      {/* Bottom Navigation */}
      <nav className="fixed bottom-0 inset-x-0 bg-white border-t-2 border-slate-200 shadow-xl z-40">
        <div className="max-w-4xl mx-auto flex items-center justify-around p-2">
          {([
            { tab: 'home',         icon: <Pill className="w-6 h-6" />,          label: 'My Pills' },
            { tab: 'wound',        icon: <Camera className="w-6 h-6" />,         label: 'Wound Check' },
            { tab: 'appointments', icon: <Calendar className="w-6 h-6" />,       label: 'Doctor' },
            { tab: 'camps',        icon: <HeartHandshake className="w-6 h-6" />, label: 'Health Camps' },
          ] as { tab: PatientTab; icon: React.ReactNode; label: string }[]).map(item => (
            <button
              key={item.tab}
              onClick={() => setActiveTab(item.tab)}
              className={`flex flex-col items-center justify-center p-2 rounded-2xl flex-1 transition-all ${
                activeTab === item.tab
                  ? 'text-emerald-700 font-black bg-emerald-50'
                  : 'text-slate-500 font-bold hover:text-slate-900'
              }`}
            >
              {item.icon}
              <span className="text-xs mt-1">{item.label}</span>
            </button>
          ))}
        </div>
      </nav>
    </div>
  );
};

export default App;
