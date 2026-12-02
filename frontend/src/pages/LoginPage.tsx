/**
 * CareMate AI — Unified Authentication Portal
 * Provides dedicated Sign In and Sign Up portals for both Patient and Caretaker roles.
 * Displays unique User IDs upon registration to enable ID-based pairing.
 */
import React, { useState } from 'react';
import { 
  Heart, 
  User, 
  ShieldCheck, 
  ArrowRight, 
  ArrowLeft, 
  Sparkles, 
  Lock, 
  Mail, 
  Eye, 
  EyeOff, 
  AlertCircle, 
  Loader2, 
  Pill, 
  Bell, 
  CheckCircle2,
  Copy,
  Phone,
  Activity,
  HeartHandshake
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth, UserRole } from '../context/AuthContext';

type AuthMode = 'signin' | 'signup';
type ActivePortal = 'select-portal' | 'patient' | 'caregiver';

export const LoginPage: React.FC = () => {
  const { login } = useAuth();
  const [authMode, setAuthMode] = useState<AuthMode>('signin');
  const [portal, setPortal] = useState<ActivePortal>('select-portal');
  
  // Common fields
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPwd, setShowPwd] = useState(false);
  const [name, setName] = useState('');
  
  // Patient specific fields
  const [age, setAge] = useState('');
  const [gender, setGender] = useState('Female');
  const [diabetesInfo, setDiabetesInfo] = useState('Type 2 Diabetes (Under Oral Medication)');
  
  // Caretaker specific fields
  const [relation, setRelation] = useState('Son');
  const [phone, setPhone] = useState('');

  // Status states
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [successData, setSuccessData] = useState<{
    role: UserRole;
    userId: number;
    name: string;
    token: string;
  } | null>(null);
  const [copied, setCopied] = useState(false);

  // Quick fill helper
  const handleQuickFill = (role: UserRole) => {
    if (role === 'patient') {
      setEmail('kalyani@caremate.demo');
      setPassword('Patient@123');
    } else {
      setEmail('rajesh@caremate.demo');
      setPassword('Caregiver@123');
    }
  };

  // Sign In handler
  const handleSignIn = async (role: UserRole) => {
    if (!email || !password) {
      setError('Please enter both email and password.');
      return;
    }
    setError('');
    setLoading(true);
    try {
      const resp = await api.login(email.trim(), password, role);
      login({
        token: resp.access_token,
        role: resp.role as UserRole,
        userId: resp.userId,
        name: resp.name,
      });
    } catch (err: any) {
      setError(err.message || 'Login failed. Please check your email and password.');
    } finally {
      setLoading(false);
    }
  };

  // Sign Up handler
  const handleSignUp = async (role: UserRole) => {
    if (!name.trim() || !email.trim() || !password) {
      setError('Please fill all required fields.');
      return;
    }
    setError('');
    setLoading(true);
    try {
      if (role === 'patient') {
        const pResp = await api.registerPatient({
          name: name.trim(),
          age: parseInt(age) || 65,
          gender,
          email: email.trim(),
          password,
          diabetesInfo: diabetesInfo.trim() || 'Type 2 Diabetes',
        });
        // Login to get token
        const loginResp = await api.login(email.trim(), password, 'patient');
        setSuccessData({
          role: 'patient',
          userId: pResp.patientId,
          name: pResp.name,
          token: loginResp.access_token,
        });
      } else {
        const cResp = await api.registerCaregiver({
          name: name.trim(),
          relation: relation.trim() || 'Family',
          phone: phone.trim() || '+91 98765 43210',
          email: email.trim(),
          password,
        });
        const loginResp = await api.login(email.trim(), password, 'caregiver');
        setSuccessData({
          role: 'caregiver',
          userId: cResp.caregiverId,
          name: cResp.name,
          token: loginResp.access_token,
        });
      }
    } catch (err: any) {
      setError(err.message || 'Registration failed. This email may already be registered.');
    } finally {
      setLoading(false);
    }
  };

  const handleCopyId = () => {
    if (successData?.userId) {
      navigator.clipboard.writeText(String(successData.userId));
      setCopied(true);
      setTimeout(() => setCopied(false), 2500);
    }
  };

  // ── Success Modal after registration showing Unique ID ───────────────────
  if (successData) {
    return (
      <div className="min-h-screen bg-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 font-['Plus_Jakarta_Sans',sans-serif]">
        <div className="max-w-md w-full bg-white p-8 rounded-3xl border-2 border-emerald-500 shadow-2xl text-center space-y-6">
          <div className="w-16 h-16 rounded-3xl bg-emerald-600 text-white flex items-center justify-center mx-auto shadow-lg">
            <CheckCircle2 className="w-10 h-10" />
          </div>

          <div>
            <span className="text-xs font-black uppercase tracking-widest text-emerald-700 bg-emerald-100 px-3 py-1 rounded-full">
              Registration Successful
            </span>
            <h2 className="text-2xl font-black text-slate-900 mt-3">
              Welcome, {successData.name}!
            </h2>
            <p className="text-xs text-slate-500 mt-1 font-medium">
              Your {successData.role === 'patient' ? 'Patient' : 'Caretaker'} account has been created.
            </p>
          </div>

          {/* Prominent Unique ID Display */}
          <div className="bg-emerald-50 border-2 border-emerald-300 rounded-2xl p-5 space-y-2">
            <span className="text-xs font-bold text-emerald-800 uppercase tracking-wider block">
              Your Unique {successData.role === 'patient' ? 'Patient' : 'Caretaker'} ID
            </span>
            <div className="flex items-center justify-center gap-3">
              <span className="text-4xl font-black text-emerald-900 tracking-tight">
                #{successData.userId}
              </span>
              <button
                onClick={handleCopyId}
                className="p-2 rounded-xl bg-emerald-200 hover:bg-emerald-300 text-emerald-900 transition-colors"
                title="Copy ID to clipboard"
              >
                <Copy className="w-5 h-5" />
              </button>
            </div>
            {copied ? (
              <p className="text-xs font-bold text-emerald-700">✓ ID copied to clipboard!</p>
            ) : (
              <p className="text-xs text-emerald-800 font-medium">
                Share this ID with your {successData.role === 'patient' ? 'caretaker' : 'patient'} so you can connect.
              </p>
            )}
          </div>

          <button
            onClick={() => {
              login({
                token: successData.token,
                role: successData.role,
                userId: successData.userId,
                name: successData.name,
              });
            }}
            className="w-full py-4 bg-emerald-600 hover:bg-emerald-700 text-white font-black text-base rounded-2xl shadow-lg transition-all flex items-center justify-center gap-2"
          >
            Proceed to Dashboard <ArrowRight className="w-5 h-5" />
          </button>
        </div>
      </div>
    );
  }

  // ── Portal Selector View ─────────────────────────────────────────────────
  if (portal === 'select-portal') {
    return (
      <div className="min-h-screen bg-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 font-['Plus_Jakarta_Sans',sans-serif]">
        <div className="max-w-xl w-full space-y-6">
          {/* Logo & Header */}
          <div className="text-center space-y-2">
            <div className="w-16 h-16 rounded-3xl bg-emerald-600 text-white flex items-center justify-center mx-auto shadow-lg">
              <Heart className="w-9 h-9 fill-current" />
            </div>
            <div className="flex items-center justify-center gap-2">
              <h1 className="text-3xl sm:text-4xl font-black text-slate-900 tracking-tight">CareMate AI</h1>
              <span className="text-xs font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 px-2.5 py-1 rounded-full flex items-center gap-1">
                <Sparkles className="w-3.5 h-3.5" /> Adaptive
              </span>
            </div>
            <p className="text-sm sm:text-base font-semibold text-slate-600">
              Elderly Diabetes Adherence & Preventive Health Assistant
            </p>
          </div>

          {/* Top Mode Toggle: Sign In vs Sign Up */}
          <div className="flex bg-slate-200/90 p-1.5 rounded-2xl max-w-sm mx-auto shadow-inner">
            <button
              type="button"
              onClick={() => { setAuthMode('signin'); setError(''); }}
              className={`flex-1 py-2.5 rounded-xl font-black text-xs sm:text-sm transition-all ${
                authMode === 'signin'
                  ? 'bg-white text-slate-900 shadow-sm'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              Sign In
            </button>
            <button
              type="button"
              onClick={() => { setAuthMode('signup'); setError(''); }}
              className={`flex-1 py-2.5 rounded-xl font-black text-xs sm:text-sm transition-all ${
                authMode === 'signup'
                  ? 'bg-emerald-600 text-white shadow-sm'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              ✨ Create Account / Sign Up
            </button>
          </div>

          <p className="text-xs font-bold text-slate-400 uppercase tracking-widest text-center">
            Select your account type to {authMode === 'signin' ? 'sign in' : 'register'}:
          </p>

          {/* Portal Selection Cards */}
          <div className="space-y-4">
            {/* Patient Portal Card */}
            <div
              onClick={() => {
                setPortal('patient');
                setError('');
                if (authMode === 'signin') handleQuickFill('patient');
              }}
              className="bg-white p-6 rounded-3xl border-2 border-slate-200 hover:border-emerald-500 hover:shadow-lg transition-all cursor-pointer group"
            >
              <div className="flex items-start justify-between gap-4">
                <div className="flex items-start gap-4">
                  <div className="w-14 h-14 rounded-2xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold shrink-0 group-hover:bg-emerald-600 group-hover:text-white transition-all">
                    <User className="w-7 h-7" />
                  </div>
                  <div>
                    <div className="flex items-center gap-2">
                      <h2 className="text-2xl font-black text-slate-900">Patient Portal</h2>
                      <span className="text-xs font-bold bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded-lg">
                        Senior Mode
                      </span>
                    </div>
                    <p className="text-sm font-semibold text-slate-600 mt-1">
                      {authMode === 'signin'
                        ? 'Sign in to view your doctor-prescribed medicines, reminders & foot checks.'
                        : 'Create a new senior patient profile with unique Patient ID.'}
                    </p>
                    <p className="text-xs text-slate-500 mt-2 flex items-center gap-1">
                      <Pill className="w-3.5 h-3.5 text-emerald-600" /> One-tap checklist, speech readouts, doctor prescription list
                    </p>
                  </div>
                </div>
                <div className="w-10 h-10 rounded-full bg-slate-100 group-hover:bg-emerald-600 group-hover:text-white flex items-center justify-center transition-all shrink-0">
                  <ArrowRight className="w-5 h-5" />
                </div>
              </div>
            </div>

            {/* Caretaker Portal Card */}
            <div
              onClick={() => {
                setPortal('caregiver');
                setError('');
                if (authMode === 'signin') handleQuickFill('caregiver');
              }}
              className="bg-white p-6 rounded-3xl border-2 border-slate-200 hover:border-blue-500 hover:shadow-lg transition-all cursor-pointer group"
            >
              <div className="flex items-start justify-between gap-4">
                <div className="flex items-start gap-4">
                  <div className="w-14 h-14 rounded-2xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold shrink-0 group-hover:bg-blue-600 group-hover:text-white transition-all">
                    <ShieldCheck className="w-7 h-7" />
                  </div>
                  <div>
                    <div className="flex items-center gap-2">
                      <h2 className="text-2xl font-black text-slate-900">Caretaker Portal</h2>
                      <span className="text-xs font-bold bg-blue-100 text-blue-800 px-2 py-0.5 rounded-lg">
                        Family / Caregiver
                      </span>
                    </div>
                    <p className="text-sm font-semibold text-slate-600 mt-1">
                      {authMode === 'signin'
                        ? 'Sign in to enter doctor prescriptions, monitor adherence & receive missed dose alerts.'
                        : 'Create a new caretaker account with unique Caretaker ID.'}
                    </p>
                    <p className="text-xs text-slate-500 mt-2 flex items-center gap-1">
                      <Bell className="w-3.5 h-3.5 text-red-500" /> Enter prescriptions, ID connect, live escalation notifications
                    </p>
                  </div>
                </div>
                <div className="w-10 h-10 rounded-full bg-slate-100 group-hover:bg-blue-600 group-hover:text-white flex items-center justify-center transition-all shrink-0">
                  <ArrowRight className="w-5 h-5" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // ── Dedicated Portal Form (Patient or Caretaker) ──────────────────────────
  const isPatient = portal === 'patient';
  const roleColor = isPatient ? 'emerald' : 'blue';

  return (
    <div className="min-h-screen bg-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 font-['Plus_Jakarta_Sans',sans-serif]">
      <div className="max-w-md w-full space-y-5">
        {/* Navigation & Mode Toggle */}
        <div className="flex items-center justify-between">
          <button
            onClick={() => { setPortal('select-portal'); setError(''); }}
            className="text-xs font-bold text-slate-500 hover:text-slate-800 flex items-center gap-1.5 transition-all"
          >
            <ArrowLeft className="w-4 h-4" /> Back to Portal Selection
          </button>

          <button
            onClick={() => {
              setAuthMode(authMode === 'signin' ? 'signup' : 'signin');
              setError('');
            }}
            className="text-xs font-bold text-emerald-700 hover:underline"
          >
            Switch to {authMode === 'signin' ? 'Sign Up' : 'Sign In'}
          </button>
        </div>

        {/* Card Form */}
        <div className={`bg-white p-7 sm:p-8 rounded-3xl border-2 ${isPatient ? 'border-emerald-500' : 'border-blue-500'} shadow-xl space-y-5`}>
          {/* Header */}
          <div className="text-center space-y-1.5">
            <div className={`w-14 h-14 rounded-2xl ${isPatient ? 'bg-emerald-600' : 'bg-blue-600'} text-white flex items-center justify-center mx-auto shadow-md`}>
              {isPatient ? <User className="w-7 h-7" /> : <ShieldCheck className="w-7 h-7" />}
            </div>
            <h2 className="text-2xl font-black text-slate-900">
              {isPatient ? 'Patient Portal' : 'Caretaker Portal'}
            </h2>
            <p className="text-xs font-semibold text-slate-500">
              {authMode === 'signin' ? 'Sign In to your account' : 'Create a new account and receive your ID'}
            </p>
          </div>

          {error && (
            <div className="p-3.5 rounded-2xl bg-red-50 text-red-700 text-xs font-semibold border border-red-200 flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          <form
            onSubmit={(e) => {
              e.preventDefault();
              if (authMode === 'signin') {
                handleSignIn(isPatient ? 'patient' : 'caregiver');
              } else {
                handleSignUp(isPatient ? 'patient' : 'caregiver');
              }
            }}
            className="space-y-4"
          >
            {/* Sign Up Extra Fields */}
            {authMode === 'signup' && (
              <>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">
                    Full Name *
                  </label>
                  <input
                    type="text"
                    required
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder={isPatient ? 'e.g. Kalyani Ramanathan' : 'e.g. Rajesh Ramanathan'}
                    className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                  />
                </div>

                {isPatient ? (
                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="block text-xs font-bold text-slate-700 mb-1">Age *</label>
                      <input
                        type="number"
                        required
                        value={age}
                        onChange={(e) => setAge(e.target.value)}
                        placeholder="68"
                        className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                      />
                    </div>
                    <div>
                      <label className="block text-xs font-bold text-slate-700 mb-1">Gender *</label>
                      <select
                        value={gender}
                        onChange={(e) => setGender(e.target.value)}
                        className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none bg-white"
                      >
                        <option>Female</option>
                        <option>Male</option>
                        <option>Other</option>
                      </select>
                    </div>
                  </div>
                ) : (
                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="block text-xs font-bold text-slate-700 mb-1">Relation to Patient *</label>
                      <input
                        type="text"
                        required
                        value={relation}
                        onChange={(e) => setRelation(e.target.value)}
                        placeholder="e.g. Son, Daughter, Nurse"
                        className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-blue-500 text-sm font-semibold outline-none"
                      />
                    </div>
                    <div>
                      <label className="block text-xs font-bold text-slate-700 mb-1">Phone Number</label>
                      <input
                        type="tel"
                        value={phone}
                        onChange={(e) => setPhone(e.target.value)}
                        placeholder="+91 98765 43210"
                        className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-blue-500 text-sm font-semibold outline-none"
                      />
                    </div>
                  </div>
                )}

                {isPatient && (
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">
                      Diabetes Condition / Medical Details
                    </label>
                    <input
                      type="text"
                      value={diabetesInfo}
                      onChange={(e) => setDiabetesInfo(e.target.value)}
                      placeholder="e.g. Type 2 Diabetes, 12 years"
                      className="w-full px-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                    />
                  </div>
                )}
              </>
            )}

            {/* Email Field */}
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Email Address *</label>
              <div className="relative">
                <Mail className="w-5 h-5 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="name@example.com"
                  className="w-full pl-11 pr-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                />
              </div>
            </div>

            {/* Password Field */}
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Password *</label>
              <div className="relative">
                <Lock className="w-5 h-5 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                <input
                  type={showPwd ? 'text' : 'password'}
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="••••••••"
                  className="w-full pl-11 pr-11 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                />
                <button
                  type="button"
                  onClick={() => setShowPwd(!showPwd)}
                  className="absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600"
                >
                  {showPwd ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
                </button>
              </div>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={loading}
              className={`w-full py-4 rounded-2xl font-black text-sm text-white shadow-md transition-all flex items-center justify-center gap-2 active:scale-98 ${
                isPatient
                  ? 'bg-emerald-600 hover:bg-emerald-700'
                  : 'bg-blue-600 hover:bg-blue-700'
              }`}
            >
              {loading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  Please wait...
                </>
              ) : authMode === 'signin' ? (
                <>Sign In as {isPatient ? 'Patient' : 'Caretaker'} ➔</>
              ) : (
                <>Create {isPatient ? 'Patient' : 'Caretaker'} Account & Get ID ➔</>
              )}
            </button>
          </form>

          {/* Quick Demo Pre-fill Option for testing */}
          {authMode === 'signin' && (
            <div className="pt-2 border-t border-slate-200">
              <button
                type="button"
                onClick={() => handleQuickFill(isPatient ? 'patient' : 'caregiver')}
                className="w-full py-2 bg-slate-50 hover:bg-slate-100 text-slate-600 text-xs font-bold rounded-xl border border-slate-200 transition-colors"
              >
                ⚡ Fill Demo Credentials ({isPatient ? 'Kalyani, Age 68' : 'Rajesh, Caretaker'})
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
