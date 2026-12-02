/**
 * CareMate AI — Registration Page
 * Separate tabs for Patient and Caregiver self-registration.
 */
import React, { useState } from 'react';
import { Heart, User, HeartHandshake, Eye, EyeOff, AlertCircle, Loader2, ArrowLeft, CheckCircle } from 'lucide-react';
import { api } from '../services/api';

interface RegisterPageProps {
  onBack: () => void;
}

type Role = 'patient' | 'caregiver';

export const RegisterPage: React.FC<RegisterPageProps> = ({ onBack }) => {
  const [role, setRole] = useState<Role>('patient');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);
  const [showPwd, setShowPwd] = useState(false);

  // Patient fields
  const [name, setName] = useState('');
  const [age, setAge] = useState('');
  const [gender, setGender] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [height, setHeight] = useState('');
  const [weight, setWeight] = useState('');
  const [diabetesInfo, setDiabetesInfo] = useState('');
  const [caregiverId, setCaregiverId] = useState('');

  // Caregiver extra fields
  const [relation, setRelation] = useState('');
  const [phone, setPhone] = useState('');
  const [address, setAddress] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      if (role === 'patient') {
        await api.registerPatient({
          name, age: parseInt(age), gender, email, password,
          height: height ? parseFloat(height) : undefined,
          weight: weight ? parseFloat(weight) : undefined,
          diabetesInfo: diabetesInfo || undefined,
          caregiverId: caregiverId ? parseInt(caregiverId) : undefined,
        });
      } else {
        await api.registerCaregiver({
          name, email, password, relation, phone, address: address || undefined,
        });
      }
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Registration failed.');
    } finally {
      setLoading(false);
    }
  };

  if (success) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50 flex items-center justify-center p-4">
        <div className="bg-white rounded-3xl shadow-xl p-10 max-w-sm w-full text-center">
          <CheckCircle className="w-16 h-16 text-emerald-500 mx-auto mb-4" />
          <h2 className="text-2xl font-black text-slate-800 mb-2">Account Created!</h2>
          <p className="text-slate-500 text-sm mb-6">
            Your {role} account has been created. You can now sign in.
          </p>
          <button
            onClick={onBack}
            className="w-full py-3.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl transition-colors"
          >
            Go to Login
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50 flex items-center justify-center p-4">
      <div className="w-full max-w-lg">
        {/* Header */}
        <div className="text-center mb-6">
          <div className="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-emerald-600 shadow-lg mb-3">
            <Heart className="w-8 h-8 text-white" />
          </div>
          <h1 className="text-2xl font-black text-slate-800">Create Account</h1>
          <p className="text-slate-500 mt-1 text-sm">CareMate AI — Preventive Care</p>
        </div>

        <div className="bg-white rounded-3xl shadow-xl p-8">
          {/* Back */}
          <button
            type="button"
            onClick={onBack}
            className="flex items-center gap-1.5 text-slate-500 hover:text-slate-700 text-sm font-semibold mb-5 transition-colors"
          >
            <ArrowLeft className="w-4 h-4" /> Back to Login
          </button>

          {/* Role Tabs */}
          <div className="flex rounded-2xl bg-slate-100 p-1 mb-6">
            {(['patient', 'caregiver'] as Role[]).map(r => (
              <button
                key={r}
                type="button"
                onClick={() => { setRole(r); setError(''); }}
                className={`flex-1 flex items-center justify-center gap-2 py-2.5 rounded-xl text-sm font-bold transition-all ${
                  role === r
                    ? 'bg-white text-emerald-700 shadow-sm'
                    : 'text-slate-500 hover:text-slate-700'
                }`}
              >
                {r === 'patient' ? <User className="w-4 h-4" /> : <HeartHandshake className="w-4 h-4" />}
                {r.charAt(0).toUpperCase() + r.slice(1)}
              </button>
            ))}
          </div>

          <form onSubmit={handleSubmit} className="space-y-4">
            {/* Common */}
            <div className="grid grid-cols-2 gap-3">
              <div className="col-span-2">
                <label className="block text-xs font-bold text-slate-600 mb-1">Full Name *</label>
                <input required value={name} onChange={e => setName(e.target.value)}
                  className="input-field" placeholder="Your full name" />
              </div>
              <div className="col-span-2">
                <label className="block text-xs font-bold text-slate-600 mb-1">Email *</label>
                <input required type="email" value={email} onChange={e => setEmail(e.target.value)}
                  className="input-field" placeholder="you@example.com" />
              </div>
              <div className="col-span-2">
                <label className="block text-xs font-bold text-slate-600 mb-1">Password *</label>
                <div className="relative">
                  <input required type={showPwd ? 'text' : 'password'} value={password}
                    onChange={e => setPassword(e.target.value)}
                    className="input-field pr-10" placeholder="Minimum 6 characters"
                    minLength={6} />
                  <button type="button" onClick={() => setShowPwd(v => !v)}
                    className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400">
                    {showPwd ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                  </button>
                </div>
              </div>
            </div>

            {/* Patient-specific */}
            {role === 'patient' && (
              <>
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Age *</label>
                    <input required type="number" min={18} max={120} value={age}
                      onChange={e => setAge(e.target.value)}
                      className="input-field" placeholder="68" />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Gender *</label>
                    <select required value={gender} onChange={e => setGender(e.target.value)}
                      className="input-field">
                      <option value="">Select</option>
                      <option>Male</option>
                      <option>Female</option>
                      <option>Other</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Height (cm)</label>
                    <input type="number" value={height} onChange={e => setHeight(e.target.value)}
                      className="input-field" placeholder="160" />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Weight (kg)</label>
                    <input type="number" value={weight} onChange={e => setWeight(e.target.value)}
                      className="input-field" placeholder="65" />
                  </div>
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">Diabetes Info</label>
                  <input value={diabetesInfo} onChange={e => setDiabetesInfo(e.target.value)}
                    className="input-field" placeholder="e.g. Type 2, HbA1c 7.8%" />
                </div>
                <div className="bg-teal-50 rounded-xl p-3 text-xs text-teal-700 font-medium flex items-start gap-2">
                  <span>💡</span>
                  <span>
                    After registering, go to <strong>My Pills → Caregiver Connection</strong> to
                    connect your caregiver by email. No need to enter an ID here.
                  </span>
                </div>
              </>
            )}

            {/* Caregiver-specific */}
            {role === 'caregiver' && (
              <>
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Relation *</label>
                    <select required value={relation} onChange={e => setRelation(e.target.value)}
                      className="input-field">
                      <option value="">Select</option>
                      <option>Son</option>
                      <option>Daughter</option>
                      <option>Spouse</option>
                      <option>Sibling</option>
                      <option>Nurse</option>
                      <option>Other</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Phone *</label>
                    <input required type="tel" value={phone} onChange={e => setPhone(e.target.value)}
                      className="input-field" placeholder="+91 98765 43210" />
                  </div>
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">Address</label>
                  <input value={address} onChange={e => setAddress(e.target.value)}
                    className="input-field" placeholder="City, State" />
                </div>
              </>
            )}

            {error && (
              <div className="flex items-start gap-2 text-red-600 bg-red-50 rounded-xl p-3 text-sm">
                <AlertCircle className="w-4 h-4 mt-0.5 shrink-0" />
                {error}
              </div>
            )}

            <button type="submit" disabled={loading}
              className="w-full py-3.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl transition-colors flex items-center justify-center gap-2 disabled:opacity-60 mt-2">
              {loading && <Loader2 className="w-4 h-4 animate-spin" />}
              {loading ? 'Creating Account...' : 'Create Account'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
};
