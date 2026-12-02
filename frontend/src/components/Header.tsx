import React, { useState } from 'react';
import { Heart, LogOut, Sparkles, Copy } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { NotificationBell } from './NotificationBell';

interface HeaderProps {
  patientName?: string;
  patientAge?: number;
}

export const Header: React.FC<HeaderProps> = ({ patientName, patientAge }) => {
  const { user, logout } = useAuth();
  const [copied, setCopied] = useState(false);

  const copyId = () => {
    if (user?.userId) {
      navigator.clipboard.writeText(String(user.userId));
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  return (
    <header className="sticky top-0 z-50 bg-white border-b-2 border-slate-200 shadow-sm">
      <div className="max-w-4xl mx-auto px-4 py-3 sm:px-6 flex items-center justify-between gap-3">
        {/* Logo */}
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-2xl bg-emerald-600 flex items-center justify-center text-white shadow-md">
            <Heart className="w-6 h-6 fill-current" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-xl font-black tracking-tight text-slate-900">CareMate AI</h1>
              <span className="hidden sm:flex text-xs font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded-full items-center gap-1">
                <Sparkles className="w-3 h-3" /> Adaptive
              </span>
            </div>
            {user && (
              <div className="flex items-center gap-1.5 flex-wrap">
                <p className="text-xs font-semibold text-slate-500">
                  {user.role === 'caregiver' ? '👨‍⚕️ Caretaker' : '👩‍🦳 Patient'} · {user.name}
                </p>
                <button
                  onClick={copyId}
                  title="Click to copy your unique ID"
                  className="bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold px-2 py-0.5 rounded-md flex items-center gap-1 transition-all"
                >
                  <Copy className="w-2.5 h-2.5" />
                  ID: #{user.userId}
                  {copied && <span className="text-emerald-600 text-[10px]">Copied!</span>}
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Right controls */}
        <div className="flex items-center gap-1">
          {user && (
            <NotificationBell userId={user.userId} role={user.role as 'patient' | 'caregiver'} />
          )}
          {user && (
            <button
              onClick={logout}
              className="flex items-center gap-1.5 text-slate-500 hover:text-red-500 text-sm font-semibold px-3 py-2 rounded-xl hover:bg-red-50 transition-all"
              aria-label="Sign out"
            >
              <LogOut className="w-4 h-4" />
              <span className="hidden sm:inline">Sign Out</span>
            </button>
          )}
        </div>
      </div>

      {/* Patient banner shown only for patient role */}
      {user?.role === 'patient' && patientName && (
        <div className="bg-emerald-50 border-t border-emerald-100 px-4 py-2 text-center text-sm font-medium text-emerald-900">
          Assisting: <strong>{patientName}</strong>
          {patientAge ? ` (${patientAge} yrs, Type 2 Diabetes)` : ''}
        </div>
      )}
    </header>
  );
};
