import React, { useState } from 'react';
import { Heart, User, ShieldCheck, ArrowRight, Sparkles, Activity, Pill, Bell } from 'lucide-react';

interface LoginProps {
  onLogin: (role: 'patient' | 'caregiver', patientId: number, caregiverId: number) => void;
}

export const Login: React.FC<LoginProps> = ({ onLogin }) => {
  const [selectedRole, setSelectedRole] = useState<'patient' | 'caregiver'>('patient');

  const handlePatientLogin = () => {
    onLogin('patient', 1, 1);
  };

  const handleCaregiverLogin = () => {
    onLogin('caregiver', 1, 1);
  };

  return (
    <div className="min-h-screen bg-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 font-['Plus_Jakarta_Sans',sans-serif]">
      <div className="max-w-xl w-full space-y-6">
        {/* App Logo & Header */}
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
          <p className="text-base font-semibold text-slate-600">
            Adaptive Medication Adherence & Preventive Care for Elderly Diabetes
          </p>
          <p className="text-xs font-bold text-slate-400 uppercase tracking-widest pt-2">
            Select Your Role to Continue
          </p>
        </div>

        {/* Role Cards */}
        <div className="grid grid-cols-1 gap-4">
          {/* Patient Card */}
          <div
            onClick={handlePatientLogin}
            className="bg-white p-6 rounded-3xl border-2 border-slate-200 hover:border-emerald-500 hover:shadow-lg transition-all cursor-pointer group relative overflow-hidden"
          >
            <div className="flex items-start justify-between gap-4">
              <div className="flex items-start gap-4">
                <div className="w-14 h-14 rounded-2xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold shrink-0 group-hover:bg-emerald-600 group-hover:text-white transition-all">
                  <User className="w-7 h-7" />
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <h3 className="text-xl font-black text-slate-900">Patient Access</h3>
                    <span className="text-xs font-bold bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded-lg">
                      Senior Friendly
                    </span>
                  </div>
                  <p className="text-sm font-semibold text-slate-600 mt-1">
                    Log in as <strong>Kalyani Ramanathan</strong> (Age 68)
                  </p>
                  <ul className="text-xs text-slate-500 mt-2 space-y-1 font-medium">
                    <li className="flex items-center gap-1.5">
                      <Pill className="w-3.5 h-3.5 text-emerald-600" /> Today's medicine schedule & 1-tap taken confirmation
                    </li>
                    <li className="flex items-center gap-1.5">
                      <Activity className="w-3.5 h-3.5 text-emerald-600" /> AI-assisted diabetic wound screening & hydration
                    </li>
                  </ul>
                </div>
              </div>
              <div className="w-10 h-10 rounded-full bg-slate-100 group-hover:bg-emerald-600 group-hover:text-white flex items-center justify-center transition-all shrink-0">
                <ArrowRight className="w-5 h-5" />
              </div>
            </div>

            <button
              onClick={(e) => { e.stopPropagation(); handlePatientLogin(); }}
              className="mt-4 w-full bg-emerald-600 hover:bg-emerald-700 text-white font-black py-3 rounded-2xl text-sm shadow-md transition-all flex items-center justify-center gap-2"
            >
              Sign In as Patient
            </button>
          </div>

          {/* Caregiver Card */}
          <div
            onClick={handleCaregiverLogin}
            className="bg-white p-6 rounded-3xl border-2 border-slate-200 hover:border-blue-500 hover:shadow-lg transition-all cursor-pointer group relative overflow-hidden"
          >
            <div className="flex items-start justify-between gap-4">
              <div className="flex items-start gap-4">
                <div className="w-14 h-14 rounded-2xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold shrink-0 group-hover:bg-blue-600 group-hover:text-white transition-all">
                  <ShieldCheck className="w-7 h-7" />
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <h3 className="text-xl font-black text-slate-900">Caretaker Portal</h3>
                    <span className="text-xs font-bold bg-blue-100 text-blue-800 px-2 py-0.5 rounded-lg">
                      Caregiver / Family
                    </span>
                  </div>
                  <p className="text-sm font-semibold text-slate-600 mt-1">
                    Log in as <strong>Rajesh Ramanathan</strong> (Son / Caretaker)
                  </p>
                  <ul className="text-xs text-slate-500 mt-2 space-y-1 font-medium">
                    <li className="flex items-center gap-1.5">
                      <Pill className="w-3.5 h-3.5 text-blue-600" /> Prescribe & add new medicines for patient
                    </li>
                    <li className="flex items-center gap-1.5">
                      <Bell className="w-3.5 h-3.5 text-red-600" /> Live urgent alerts when patient misses doses
                    </li>
                  </ul>
                </div>
              </div>
              <div className="w-10 h-10 rounded-full bg-slate-100 group-hover:bg-blue-600 group-hover:text-white flex items-center justify-center transition-all shrink-0">
                <ArrowRight className="w-5 h-5" />
              </div>
            </div>

            <button
              onClick={(e) => { e.stopPropagation(); handleCaregiverLogin(); }}
              className="mt-4 w-full bg-blue-600 hover:bg-blue-700 text-white font-black py-3 rounded-2xl text-sm shadow-md transition-all flex items-center justify-center gap-2"
            >
              Sign In as Caretaker
            </button>
          </div>
        </div>

        {/* Security / Academic Project Footer */}
        <div className="text-center text-xs font-semibold text-slate-400">
          SWE3004 Capstone Project • VIT Vellore • Prasath Krishna AG (22MIS0540)
        </div>
      </div>
    </div>
  );
};
